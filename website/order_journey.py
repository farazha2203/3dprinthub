from django.core.exceptions import ValidationError
from django.db import transaction
from django.utils import timezone

from .models import Order, OrderJourneyEvent, OrderJourneyStep, ServiceOrderDelivery


DEFAULT_STEPS = [
    ("بررسی اولیه سفارش", "درخواست ثبت‌شده بررسی و برای ادامه کار آماده می‌شود.", "none"),
    ("بررسی فنی و امکان‌سنجی", "جزئیات فنی، فایل‌ها و امکان ساخت بررسی می‌شود.", "none"),
    ("اعلام هزینه و تأیید سفارش", "پیش‌فاکتور و جزئیات سفارش برای بررسی در دسترس است.", "confirm"),
    ("پرداخت و هزینه‌های تکمیلی", "در صورت وجود هزینهٔ اضافه، مبلغ و علت آن اعلام می‌شود.", "payment"),
    ("ساخت و کنترل کیفیت", "سفارش در حال ساخت و سپس کنترل کیفیت است.", "none"),
    ("ثبت نشانی و آماده‌سازی ارسال", "نشانی تحویل را بررسی یا انتخاب کنید.", "address"),
    ("ارسال و تحویل", "اطلاعات ارسال و تحویل سفارش ثبت می‌شود.", "none"),
]


def record_event(order, step, actor, event_type, public_message="", internal_message="", metadata=None):
    return OrderJourneyEvent.objects.create(
        order=order,
        step=step,
        actor=actor if getattr(actor, "is_authenticated", False) else None,
        event_type=event_type,
        public_message=public_message or "",
        internal_message=internal_message or "",
        metadata=metadata or {},
    )


def seed_order_journey(order, *, actor=None):
    if order.journey_steps.exists():
        return list(order.journey_steps.all())
    # The legacy order status is too coarse to prove operational history.
    quote = getattr(order, "quote", None)
    try:
        delivery = order.service_delivery
    except ServiceOrderDelivery.DoesNotExist:
        delivery = None
    delivery_status = delivery.status if delivery else None
    completed_count = legacy_completed_count(
        order, quote_status=quote.status if quote else None, delivery_status=delivery_status
    )
    steps = []
    for index, (title, description, action) in enumerate(DEFAULT_STEPS, start=1):
        if order.status == "cancelled":
            status = "skipped"
        elif index <= completed_count:
            status = "completed"
        elif index == completed_count + 1:
            status = "in_progress"
        else:
            status = "pending"
        steps.append(OrderJourneyStep(
            order=order, number=index, title=title,
            public_description=description, action_type=action, status=status,
            completed_at=(
                delivery.delivered_at
                if delivery_status == "delivered" and delivery and index == len(DEFAULT_STEPS)
                else None
            ),
        ))
    OrderJourneyStep.objects.bulk_create(steps)
    record_event(order, None, actor, "created", "مسیر پیگیری سفارش ایجاد شد.")
    return list(order.journey_steps.all())


def legacy_completed_count(order, *, quote_status=None, delivery_status=None):
    if order.status == "cancelled":
        return 0
    if delivery_status == "delivered" or order.status == "done":
        return len(DEFAULT_STEPS)
    if quote_status == "accepted":
        return 2
    return 0


def current_step(order):
    return order.journey_steps.exclude(status__in=["completed", "skipped"]).order_by("number", "id").first()


@transaction.atomic
def request_customer_action(step, actor):
    step = OrderJourneyStep.objects.select_for_update().select_related("order").get(pk=step.pk)
    active = current_step(step.order)
    if not active or active.pk != step.pk:
        raise ValidationError("فقط مرحلهٔ فعال می‌تواند برای مشتری ارسال شود.")
    if step.status in {"completed", "skipped", "waiting_customer", "customer_replied"}:
        raise ValidationError("این مرحله بسته شده است یا درخواست آن قبلاً ارسال شده است.")
    if step.action_type == "none":
        raise ValidationError("برای این مرحله اقدامی از مشتری تعریف نشده است.")
    if step.action_type == "payment":
        # Do not silently add an unallocated charge to a frozen quote. Until a
        # dedicated adjustment/ledger flow exists, ask for a manual review only.
        raise ValidationError("درخواست هزینهٔ اضافه فعلاً از ویزارد قابل پرداخت نیست؛ مبلغ باید از مسیر مالیِ ثبت‌شده بررسی شود.")
    step.status = "waiting_customer"
    step.requested_at = timezone.now()
    step.save()
    record_event(step.order, step, actor, "requested", step.public_description, step.internal_note)
    return step


@transaction.atomic
def submit_customer_response(step, customer, *, response="", address=None):
    step = OrderJourneyStep.objects.select_for_update().select_related("order").get(pk=step.pk)
    if step.order.customer_id != customer.pk:
        raise ValidationError("دسترسی به این سفارش مجاز نیست.")
    active = current_step(step.order)
    if not active or active.pk != step.pk or step.status != "waiting_customer":
        raise ValidationError("در حال حاضر پاسخی برای این مرحله پذیرفته نمی‌شود.")
    if step.action_type == "payment":
        raise ValidationError("پرداخت از مسیر امن پیش‌فاکتور انجام می‌شود.")
    if step.action_type == "address":
        if not address or address.user_id != customer.pk:
            raise ValidationError("یک نشانی متعلق به حساب خود انتخاب کنید.")
        step.address_snapshot = {
            "title": address.title, "full_name": address.full_name, "phone": address.phone,
            "province": address.province, "county": address.county, "city": address.city,
            "district": address.district, "address": address.address, "postal_code": address.postal_code,
            "plaque": address.plaque, "unit": address.unit, "delivery_notes": address.delivery_notes,
        }
    elif step.action_type == "confirm":
        quote = getattr(step.order, "quote", None)
        if quote and quote.status != "accepted":
            raise ValidationError("ابتدا پیش‌فاکتور را در صفحهٔ آن تأیید کنید.")
        step.customer_response = response.strip() or "تأیید شد"
    else:
        if not response.strip():
            raise ValidationError("پاسخ خود را وارد کنید.")
        step.customer_response = response.strip()
    step.status = "customer_replied"
    step.save()
    record_event(step.order, step, customer, "customer_response", step.customer_response or "نشانی ارسال ثبت شد.")
    return step


@transaction.atomic
def advance_step(step, actor, *, override_reason=""):
    step = OrderJourneyStep.objects.select_for_update().select_related("order").get(pk=step.pk)
    if step.status in {"completed", "skipped"}:
        raise ValidationError("این مرحله قبلاً بسته شده است.")
    active = current_step(step.order)
    if not active or active.pk != step.pk:
        raise ValidationError("فقط مرحلهٔ فعال قابل ادامه است.")
    blocked_reason = ""
    if step.status == "waiting_customer":
        blocked_reason = "پاسخ یا اقدام مشتری هنوز ثبت نشده است."
    elif step.action_type in {"confirm", "address", "response"} and step.status != "customer_replied":
        blocked_reason = "اقدام درخواستی مشتری هنوز ثبت نشده است."
    if blocked_reason and not override_reason.strip():
        raise ValidationError(blocked_reason + " برای عبور ادمین باید دلیل ثبت شود.")
    step.status = "completed"
    step.completed_at = timezone.now()
    step.save()
    if override_reason.strip():
        record_event(step.order, step, actor, "override", override_reason.strip(), blocked_reason)
    else:
        record_event(step.order, step, actor, "advanced", "این مرحله تکمیل شد.")
    next_item = current_step(step.order)
    if next_item and next_item.status == "pending":
        next_item.status = "in_progress"
        next_item.save(update_fields=["status", "updated_at"])
    if (
        not step.order.journey_steps.exclude(status="completed").exists()
        and step.order.status != "cancelled"
        and step.order.status != "done"
    ):
        step.order.status = "done"
        step.order.save(update_fields=["status"])
    return step


@transaction.atomic
def skip_step(step, actor, reason):
    step = OrderJourneyStep.objects.select_for_update().select_related("order").get(pk=step.pk)
    active = current_step(step.order)
    if not active or active.pk != step.pk:
        raise ValidationError("فقط مرحلهٔ فعال قابل رد است.")
    if not reason.strip():
        raise ValidationError("برای رد مرحله دلیل لازم است.")
    step.status = "skipped"
    step.charge_active = False
    step.completed_at = timezone.now()
    step.save()
    record_event(step.order, step, actor, "skipped", "", reason.strip())
    next_item = current_step(step.order)
    if next_item and next_item.status == "pending":
        next_item.status = "in_progress"
        next_item.save(update_fields=["status", "updated_at"])
    return step
