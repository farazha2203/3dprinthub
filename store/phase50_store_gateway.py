from __future__ import annotations

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError
from django.db import transaction
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse
from django.utils import timezone
from urllib.parse import urlsplit
from django.views.decorators.http import require_GET, require_POST

from website.models import SiteSetting
from website.payment_gateways import gateway_configuration_status, get_payment_gateway
from website.payment_gateways.base import PaymentGatewayError, PaymentGatewayTemporaryError

from .models import StoreOrder, StorePayment
from .services import mark_store_payment_paid


def _safe_provider_payload(value):
    if isinstance(value, dict):
        return {key: ("[redacted]" if str(key).lower() in {"card_pan", "card_hash"} else _safe_provider_payload(item)) for key, item in value.items()}
    if isinstance(value, list):
        return [_safe_provider_payload(item) for item in value]
    return value


def _trusted_checkout_url(url, authority):
    parsed = urlsplit(str(url or ""))
    return (
        parsed.scheme == "https"
        and parsed.hostname in {"payment.zarinpal.com", "sandbox.zarinpal.com"}
        and parsed.path.rstrip("/").endswith(f"/StartPay/{authority}")
        and not parsed.username
        and not parsed.password
    )


def _site_setting():
    return SiteSetting.objects.first()


def reconcile_gateway_payment(payment_id, *, actor=None):
    """Re-verify one saved gateway Authority without creating another charge."""
    payment = StorePayment.objects.select_related("order").get(pk=payment_id)
    if payment.method != "gateway" or payment.status != "pending" or not payment.authority:
        return "not_eligible"
    snapshot = payment.raw_response if isinstance(payment.raw_response, dict) else {}
    gateway_amount = snapshot.get("gateway_amount")
    currency = snapshot.get("currency")
    if not gateway_amount or currency not in {"IRT", "IRR"}:
        return "snapshot_missing"

    gateway = get_payment_gateway(_site_setting(), require_enabled=False, provider_slug="zarinpal", encrypted_snapshot=payment.gateway_config_encrypted)
    checked_at = timezone.now().isoformat()
    try:
        result = gateway.verify_payment(
            amount_toman=payment.amount,
            authority=payment.authority,
            gateway_amount=gateway_amount,
            currency=currency,
        )
    except PaymentGatewayError as exc:
        with transaction.atomic():
            locked = StorePayment.objects.select_for_update().get(pk=payment.pk)
            if locked.status == "paid":
                return "paid"
            if locked.status != "pending":
                return "not_eligible"
            locked.raw_response = {
                **(locked.raw_response if isinstance(locked.raw_response, dict) else {}),
                "verify_state": "unknown",
                "verified_at": checked_at,
                "verify_error": _safe_provider_payload(exc.payload),
            }
            locked.note = f"تطبیق مجدد درگاه هنوز نتیجه قطعی نداد: {exc.message}"[:500]
            locked.save(update_fields=["raw_response", "note", "updated_at"])
        return "unknown"

    if not result.success or not result.ref_id:
        with transaction.atomic():
            locked = StorePayment.objects.select_for_update().get(pk=payment.pk)
            if locked.status == "paid":
                return "paid"
            if locked.status != "pending":
                return "not_eligible"
            locked.raw_response = {
                **(locked.raw_response if isinstance(locked.raw_response, dict) else {}),
                "verify_state": "not_verified",
                "verified_at": checked_at,
                "verify": _safe_provider_payload(result.raw_response),
            }
            locked.note = f"زرین‌پال پرداخت این Authority را تأیید نکرد: {result.message}"[:500]
            locked.save(update_fields=["raw_response", "note", "updated_at"])
        return "not_verified"

    with transaction.atomic():
        locked = StorePayment.objects.select_for_update().select_related("order").get(pk=payment.pk)
        if locked.status == "paid":
            return "paid"
        if locked.status != "pending" or locked.authority != payment.authority:
            return "not_eligible"
        locked_order = StoreOrder.objects.select_for_update().get(pk=locked.order_id)
        if locked_order.status in {"cancelled", "refunded"}:
            locked.ref_id = str(result.ref_id)
            locked.raw_response = {
                **(locked.raw_response if isinstance(locked.raw_response, dict) else {}),
                "verify_state": "verified_order_terminal",
                "verified_at": checked_at,
                "verify": _safe_provider_payload(result.raw_response),
            }
            locked.note = "زرین‌پال پرداخت را تأیید کرده اما سفارش لغو/مسترد شده است؛ تطبیق مالی دستی لازم است و تکمیل خودکار انجام نشد."
            locked.save(update_fields=["ref_id", "raw_response", "note", "updated_at"])
            return "reconciliation_required"
        if locked.amount != locked_order.total_amount:
            locked.raw_response = {
                **(locked.raw_response if isinstance(locked.raw_response, dict) else {}),
                "verify_state": "amount_mismatch",
                "verified_at": checked_at,
                "verify": _safe_provider_payload(result.raw_response),
            }
            locked.note = "مبلغ پرداخت با مبلغ نهایی سفارش تطبیق ندارد و به تأیید خودکار نمی‌رسد."
            locked.save(update_fields=["raw_response", "note", "updated_at"])
            return "amount_mismatch"
        locked.raw_response = {
            **(locked.raw_response if isinstance(locked.raw_response, dict) else {}),
            "verify_state": "verified",
            "verified_at": checked_at,
            "verify": _safe_provider_payload(result.raw_response),
        }
        locked.save(update_fields=["raw_response", "updated_at"])
        mark_store_payment_paid(locked, ref_id=result.ref_id, actor=actor)
    return "paid"


@login_required
def gateway_start_view(request, order_number):
    order = get_object_or_404(StoreOrder, order_number=order_number, user=request.user)
    if order.payment_status == "paid":
        return redirect("store:order_success", order_number=order.order_number)
    if order.status in {"cancelled", "refunded"}:
        messages.error(request, "این سفارش دیگر برای پرداخت فعال نیست.")
        return redirect("store:order_detail", order_number=order.order_number)
    if not order.can_pay:
        messages.error(request, "وضعیت فعلی سفارش برای شروع پرداخت مناسب نیست.")
        return redirect("store:order_detail", order_number=order.order_number)

    setting = _site_setting()
    ready, reason = gateway_configuration_status(setting)
    if not ready:
        messages.error(request, reason)
        return redirect("store:order_detail", order_number=order.order_number)
    minimum = int(getattr(setting, "online_payment_minimum_toman", 0) or 0)
    maximum = getattr(setting, "online_payment_maximum_toman", None)
    if minimum and order.total_amount < minimum:
        messages.error(request, f"حداقل مبلغ پرداخت آنلاین {minimum:,} تومان است؛ روش پرداخت دیگری را انتخاب کنید.")
        return redirect("store:order_detail", order_number=order.order_number)
    if maximum and order.total_amount > int(maximum):
        messages.error(request, f"حداکثر مبلغ پرداخت آنلاین {int(maximum):,} تومان است؛ روش پرداخت دیگری را انتخاب کنید.")
        return redirect("store:order_detail", order_number=order.order_number)
    gateway = get_payment_gateway(setting)

    with transaction.atomic():
        order = StoreOrder.objects.select_for_update().get(pk=order.pk)
        payment = order.payments.filter(method="gateway", status="pending").order_by("-created_at").first()
        if payment and payment.authority:
            verify_state = payment.raw_response.get("verify_state") if isinstance(payment.raw_response, dict) else ""
            if verify_state in {"unknown", "not_verified", "amount_mismatch"}:
                messages.warning(request, "وضعیت این پرداخت نیازمند تطبیق است؛ دوباره وارد درگاه نشوید. از گزینهٔ بررسی وضعیت همین سفارش استفاده کنید.")
                return redirect("store:order_detail", order_number=order.order_number)
            checkout_url = payment.raw_response.get("checkout_url") if isinstance(payment.raw_response, dict) else ""
            if checkout_url and _trusted_checkout_url(checkout_url, payment.authority):
                return redirect(checkout_url)
            messages.error(request, "نشانی پرداخت قبلی ذخیره نشده است؛ برای تطبیق پرداخت با پشتیبانی تماس بگیرید.")
            return redirect("store:order_detail", order_number=order.order_number)
        if not payment:
            payment = StorePayment.objects.create(order=order, amount=order.total_amount, method="gateway", status="pending")
        if payment.amount != order.total_amount:
            messages.error(request, "مبلغ سفارش تغییر کرده است؛ پیش از پرداخت با پشتیبانی تماس بگیرید.")
            return redirect("store:order_detail", order_number=order.order_number)
        request_state = payment.raw_response.get("request_state")
        if request_state in {"requesting", "unknown"}:
            messages.warning(request, "وضعیت درخواست قبلی درگاه نامشخص است؛ برای جلوگیری از پرداخت تکراری، با پشتیبانی تماس بگیرید.")
            return redirect("store:order_detail", order_number=order.order_number)
        payment.raw_response = {"request_state": "requesting", "requested_at": timezone.now().isoformat()}
        from website.payment_secret_storage import encrypt_current_payment_config
        payment.gateway_config_encrypted = encrypt_current_payment_config(setting, gateway)
        payment.save(update_fields=["raw_response", "gateway_config_encrypted", "updated_at"])

    callback = request.build_absolute_uri(reverse("store:gateway_callback", kwargs={"callback_token": payment.callback_token}))
    try:
        result = gateway.create_payment(
            amount_toman=payment.amount,
            callback_url=callback,
            description=f"3DPrintHub | سفارش فروشگاه {order.order_number}"[:255],
            mobile=order.phone,
            email=order.email,
        )
    except PaymentGatewayTemporaryError as exc:
        StorePayment.objects.filter(pk=payment.pk, status="pending", authority="").update(
            raw_response={"request_state": "unknown", "message": exc.message[:250]},
            note=exc.message[:500],
            updated_at=timezone.now(),
        )
        messages.error(request, "پاسخ قطعی از درگاه دریافت نشد؛ برای جلوگیری از پرداخت تکراری درخواست را دوباره ثبت نکنید.")
        return redirect("store:order_detail", order_number=order.order_number)
    except PaymentGatewayError as exc:
        StorePayment.objects.filter(pk=payment.pk, status="pending", authority="").update(
            raw_response={"request_state": "failed", "message": exc.message[:250], "provider": exc.payload},
            note=exc.message[:500],
            status="failed",
            updated_at=timezone.now(),
        )
        messages.error(request, exc.message)
        return redirect("store:order_detail", order_number=order.order_number)

    if not _trusted_checkout_url(result.checkout_url, result.authority):
        StorePayment.objects.filter(pk=payment.pk, status="pending", authority="").update(
            authority=result.authority,
            raw_response={"request_state": "unknown", "message": "Provider returned an untrusted redirect URL."},
            note="نشانی بازگشتی درگاه از دامنهٔ رسمی زرین‌پال نبود؛ نیازمند بررسی اپراتور است.",
            updated_at=timezone.now(),
        )
        messages.error(request, "نشانی امن درگاه تأیید نشد؛ برای جلوگیری از هدایت ناامن، با پشتیبانی تماس بگیرید.")
        return redirect("store:order_detail", order_number=order.order_number)

    changed = StorePayment.objects.filter(pk=payment.pk, status="pending", authority="").update(
        authority=result.authority,
        raw_response={
            "request_state": "ready",
            "currency": gateway.currency,
            "gateway_amount": gateway.amount_for_provider(payment.amount),
            "checkout_url": result.checkout_url,
            "response": _safe_provider_payload(result.raw_response),
        },
        note=result.message[:500],
        updated_at=timezone.now(),
    )
    if not changed:
        messages.error(request, "پاسخ درخواست درگاه ثبت نشد؛ برای جلوگیری از پرداخت تکراری سفارش را بررسی کنید.")
        return redirect("store:order_detail", order_number=order.order_number)
    return redirect(result.checkout_url)


@require_GET
def gateway_callback_view(request, callback_token):
    try:
        payment = StorePayment.objects.select_related("order").get(callback_token=callback_token)
    except StorePayment.DoesNotExist as exc:
        raise Http404 from exc

    order = payment.order
    if payment.status == "paid":
        return redirect("store:order_success", order_number=order.order_number)
    if payment.method != "gateway" or not payment.authority or payment.status != "pending":
        return redirect("store:order_detail", order_number=order.order_number)

    status_value = str(request.GET.get("Status") or "").upper()
    authority = str(request.GET.get("Authority") or "").strip()
    if status_value != "OK" or authority != payment.authority:
        if authority == payment.authority and status_value != "OK":
            StorePayment.objects.filter(pk=payment.pk, status="pending").update(
                note="Callback تکمیل پرداخت را اعلام نکرد؛ برای نتیجه قطعی از Verify سروری استفاده می‌شود.",
                raw_response={
                    **(payment.raw_response if isinstance(payment.raw_response, dict) else {}),
                    "callback_state": "not_completed",
                },
                updated_at=timezone.now(),
            )
        return redirect("store:order_detail", order_number=order.order_number)

    setting = _site_setting()
    try:
        gateway = get_payment_gateway(setting, require_enabled=False, provider_slug="zarinpal", encrypted_snapshot=payment.gateway_config_encrypted)
        request_snapshot = payment.raw_response if isinstance(payment.raw_response, dict) else {}
        result = gateway.verify_payment(
            amount_toman=payment.amount,
            authority=payment.authority,
            gateway_amount=request_snapshot.get("gateway_amount"),
            currency=request_snapshot.get("currency"),
        )
    except PaymentGatewayTemporaryError as exc:
        with transaction.atomic():
            locked = StorePayment.objects.select_for_update().get(pk=payment.pk)
            if locked.status == "pending":
                locked.raw_response = {
                    **(locked.raw_response if isinstance(locked.raw_response, dict) else {}),
                    "verify_state": "unknown",
                    "verified_at": timezone.now().isoformat(),
                    "verify_error": _safe_provider_payload(exc.payload),
                }
                locked.note = f"تأیید موقتاً نامشخص است: {exc.message}"[:500]
                locked.save(update_fields=["raw_response", "note", "updated_at"])
        return redirect("store:order_detail", order_number=order.order_number)
    except PaymentGatewayError as exc:
        StorePayment.objects.filter(pk=payment.pk, status="pending").update(
            status="failed", note=exc.message[:500], raw_response=_safe_provider_payload(exc.payload), updated_at=timezone.now()
        )
        return redirect("store:order_detail", order_number=order.order_number)

    if not result.success or not result.ref_id:
        StorePayment.objects.filter(pk=payment.pk, status="pending").update(
            status="failed", note=result.message[:500],
            raw_response={**request_snapshot, "verify_state": "not_verified", "verified_at": timezone.now().isoformat(), "verify": _safe_provider_payload(result.raw_response)},
            updated_at=timezone.now()
        )
        return redirect("store:order_detail", order_number=order.order_number)

    try:
        with transaction.atomic():
            locked = StorePayment.objects.select_for_update().get(pk=payment.pk)
            locked_order = StoreOrder.objects.select_for_update().get(pk=locked.order_id)
            if locked.status == "paid":
                return redirect("store:order_success", order_number=order.order_number)
            if locked.status != "pending":
                return redirect("store:order_detail", order_number=order.order_number)
            if locked_order.status in {"cancelled", "refunded"}:
                locked.ref_id = str(result.ref_id)
                locked.raw_response = {
                    **(locked.raw_response if isinstance(locked.raw_response, dict) else {}),
                    "verify_state": "verified_order_terminal",
                    "verified_at": timezone.now().isoformat(),
                    "verify": _safe_provider_payload(result.raw_response),
                }
                locked.note = "زرین‌پال پرداخت را تأیید کرده اما سفارش لغو/مسترد شده است؛ تطبیق مالی دستی لازم است و تکمیل خودکار انجام نشد."
                locked.save(update_fields=["ref_id", "raw_response", "note", "updated_at"])
                return redirect("store:order_detail", order_number=order.order_number)
            if locked.amount != locked_order.total_amount:
                raise ValidationError("مبلغ ثبت‌شده پرداخت با مبلغ نهایی سفارش برابر نیست.")
            locked.raw_response = {
                **(locked.raw_response if isinstance(locked.raw_response, dict) else {}),
                "verify_state": "verified",
                "verified_at": timezone.now().isoformat(),
                "verify": _safe_provider_payload(result.raw_response),
            }
            locked.save(update_fields=["raw_response", "updated_at"])
            mark_store_payment_paid(locked, ref_id=result.ref_id)
    except ValidationError as exc:
        StorePayment.objects.filter(pk=payment.pk).update(note=str(exc)[:500], updated_at=timezone.now())
        return redirect("store:order_detail", order_number=order.order_number)
    return redirect("store:order_success", order_number=order.order_number)


@login_required
@require_POST
def gateway_check_view(request, order_number):
    order = get_object_or_404(StoreOrder, order_number=order_number, user=request.user)
    payment = order.payments.filter(method="gateway", status="pending").exclude(authority="").order_by("-created_at").first()
    if not payment:
        messages.info(request, "پرداخت درگاهیِ قابل بررسی برای این سفارش پیدا نشد.")
        return redirect("store:order_detail", order_number=order.order_number)

    result = reconcile_gateway_payment(payment.pk, actor=request.user)
    if result == "paid":
        messages.success(request, "پرداخت از زرین‌پال تأیید شد و سفارش تکمیل شد.")
    elif result == "unknown":
        messages.warning(request, "زرین‌پال هنوز پاسخ قطعی نداده است؛ سفارش شما ثبت و برای بررسی نگه داشته شد. دوباره پرداخت نکنید.")
    elif result == "not_verified":
        messages.warning(request, "زرین‌پال این تلاش را تأیید نکرده است؛ تا روشن‌شدن وضعیت، پرداخت تازه شروع نکنید.")
    elif result == "amount_mismatch":
        messages.error(request, "مبلغ پرداخت با سفارش تطبیق ندارد و برای بررسی اپراتور نگه داشته شد.")
    else:
        messages.info(request, "این پرداخت اکنون قابل بررسی نیست؛ صفحه را تازه‌سازی کنید یا با پشتیبانی تماس بگیرید.")
    return redirect("store:order_detail", order_number=order.order_number)
