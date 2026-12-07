import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


DEFAULTS = [
    ("بررسی اولیه سفارش", "درخواست ثبت‌شده بررسی و برای ادامه کار آماده می‌شود.", "none"),
    ("بررسی فنی و امکان‌سنجی", "جزئیات فنی، فایل‌ها و امکان ساخت بررسی می‌شود.", "none"),
    ("اعلام هزینه و تأیید سفارش", "پیش‌فاکتور و جزئیات سفارش برای بررسی در دسترس است.", "confirm"),
    ("پرداخت و هزینه‌های تکمیلی", "در صورت وجود هزینهٔ اضافه، مبلغ و علت آن اعلام می‌شود.", "payment"),
    ("ساخت و کنترل کیفیت", "سفارش در حال ساخت و سپس کنترل کیفیت است.", "none"),
    ("ثبت نشانی و آماده‌سازی ارسال", "نشانی تحویل را بررسی یا انتخاب کنید.", "address"),
    ("ارسال و تحویل", "اطلاعات ارسال و تحویل سفارش ثبت می‌شود.", "none"),
]


def legacy_completed_count(order, quote_status=None):
    if order.status == "cancelled":
        return 0
    if order.status == "done":
        return len(DEFAULTS)
    if quote_status == "accepted":
        return 2
    return 0


def seed_existing_orders(apps, schema_editor):
    Order = apps.get_model("website", "Order")
    Quote = apps.get_model("website", "Quote")
    Step = apps.get_model("website", "OrderJourneyStep")
    Event = apps.get_model("website", "OrderJourneyEvent")
    db = schema_editor.connection.alias
    accepted_quote_order_ids = set(
        Quote.objects.using(db).filter(status="accepted").values_list("order_id", flat=True)
    )
    for order in Order.objects.using(db).all().iterator(chunk_size=500):
        quote_status = "accepted" if order.pk in accepted_quote_order_ids else None
        completed = legacy_completed_count(order, quote_status)
        rows = []
        for number, (title, description, action) in enumerate(DEFAULTS, 1):
            if order.status == "cancelled":
                status = "skipped"
            elif number <= completed:
                status = "completed"
            elif number == completed + 1:
                status = "in_progress"
            else:
                status = "pending"
            rows.append(Step(
                order_id=order.pk, number=number, title=title,
                public_description=description, action_type=action, status=status,
            ))
        Step.objects.using(db).bulk_create(rows)
        Event.objects.using(db).create(
            order_id=order.pk, event_type="created",
            public_message="مسیر پیگیری سفارش ایجاد شد.",
            metadata={"source": "phase50_a2u_migration"},
        )


class Migration(migrations.Migration):
    dependencies = [
        ("website", "0028_service_credit_refund_ledger"),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name="OrderJourneyStep",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("number", models.PositiveSmallIntegerField()),
                ("title", models.CharField(max_length=160)),
                ("public_description", models.TextField(blank=True)),
                ("internal_note", models.TextField(blank=True)),
                ("action_type", models.CharField(choices=[("none", "بدون اقدام مشتری"), ("confirm", "تأیید مشتری"), ("address", "ثبت نشانی ارسال"), ("payment", "پرداخت مبلغ اضافه"), ("response", "ارسال پاسخ")], default="none", max_length=20)),
                ("status", models.CharField(choices=[("pending", "در انتظار"), ("in_progress", "در حال انجام"), ("waiting_customer", "منتظر مشتری"), ("customer_replied", "پاسخ مشتری ثبت شد"), ("completed", "تکمیل‌شده"), ("skipped", "ردشده")], default="pending", max_length=24)),
                ("requested_amount", models.PositiveBigIntegerField(default=0)),
                ("charge_active", models.BooleanField(default=False)),
                ("payment_baseline_id", models.PositiveBigIntegerField(default=0)),
                ("customer_response", models.TextField(blank=True)),
                ("address_snapshot", models.JSONField(blank=True, default=dict)),
                ("requested_at", models.DateTimeField(blank=True, null=True)),
                ("completed_at", models.DateTimeField(blank=True, null=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("order", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="journey_steps", to="website.order")),
            ],
            options={"ordering": ["number", "id"], "verbose_name": "مرحله مسیر سفارش", "verbose_name_plural": "مراحل مسیر سفارش"},
        ),
        migrations.CreateModel(
            name="OrderJourneyEvent",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("event_type", models.CharField(choices=[("created", "ایجاد مسیر"), ("edited", "ویرایش مرحله"), ("requested", "درخواست اقدام"), ("customer_response", "پاسخ مشتری"), ("advanced", "ادامه مرحله"), ("skipped", "رد مرحله"), ("override", "عبور با مجوز ادمین")], max_length=24)),
                ("public_message", models.TextField(blank=True)),
                ("internal_message", models.TextField(blank=True)),
                ("metadata", models.JSONField(blank=True, default=dict)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("actor", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL)),
                ("order", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="journey_events", to="website.order")),
                ("step", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="events", to="website.orderjourneystep")),
            ],
            options={"ordering": ["created_at", "id"], "verbose_name": "رویداد مسیر سفارش", "verbose_name_plural": "رویدادهای مسیر سفارش"},
        ),
        migrations.AddConstraint(
            model_name="orderjourneystep",
            constraint=models.UniqueConstraint(fields=("order", "number"), name="web_order_journey_num_uniq"),
        ),
        migrations.RunPython(seed_existing_orders, migrations.RunPython.noop),
    ]
