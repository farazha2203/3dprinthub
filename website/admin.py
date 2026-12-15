from django import forms
from django.conf import settings
from django.contrib import admin, messages
from django.core.exceptions import ImproperlyConfigured
from django.db import models
from django.utils.html import format_html
from django.utils.safestring import mark_safe
from django.urls import path, reverse



from .models import (
    SiteSetting,
    Material,
    IndustryRecommendation,
    PartRecommendation,
    PortfolioItem,
    CustomerProfile,
    Testimonial,
    Product,
    FAQ,
    Order,
    OrderImage,
    Quote,
    Payment,
    PaymentLedgerEntry,
    ServiceOrderDelivery,
    ServiceCreditNote,
    ServiceRefund,
    OrderReview,
)

@admin.register(CustomerProfile)
class CustomerProfileAdmin(admin.ModelAdmin):
    list_display = ["avatar_preview", "first_name", "last_name", "phone", "national_code", "company_name", "created_at"]
    search_fields = ["first_name", "last_name", "father_name", "phone", "company_name", "national_code"]
    list_filter = ["gender", "created_at"]
    readonly_fields = ["avatar_preview", "created_at"]
    fieldsets = (
        ("حساب کاربری", {"fields": ("user", "avatar", "avatar_preview", "phone")}),
        ("مشخصات هویتی", {"fields": ("first_name", "last_name", "father_name", "birth_date", "gender", "national_code")}),
        ("اطلاعات تکمیلی", {"fields": ("landline", "occupation", "company_name", "address", "created_at")}),
    )

    @admin.display(description="تصویر")
    def avatar_preview(self, obj):
        if obj and obj.avatar:
            return format_html('<img src="{}" style="width:44px;height:44px;border-radius:50%;object-fit:cover">', obj.avatar.url)
        return "—"

@admin.register(OrderReview)
class OrderReviewAdmin(admin.ModelAdmin):
    list_display = [
        "order",
        "customer",
        "rating",
        "is_approved",
        "display_on_site",
        "created_at",
    ]

    list_filter = [
        "rating",
        "is_approved",
        "display_on_site",
        "created_at",
    ]

    search_fields = [
        "order__first_name",
        "order__last_name",
        "order__phone",
        "customer__username",
        "comment",
    ]

    actions = ["approve_reviews", "hide_from_site"]

    @admin.action(description="تأیید نظرات انتخاب‌شده")
    def approve_reviews(self, request, queryset):
        queryset.update(is_approved=True)

    @admin.action(description="عدم نمایش در سایت")
    def hide_from_site(self, request, queryset):
        queryset.update(display_on_site=False)


@admin.register(SiteSetting)
class SiteSettingAdmin(admin.ModelAdmin):
    change_form_template = "admin/website/sitesetting/change_form.html"
    list_display = [
        "brand_name", "phone", "whatsapp", "telegram", "email",
        "telegram_operator_enabled", "default_deposit_percent",
        "online_payment_enabled", "online_payment_provider",
    ]
    readonly_fields = ["telegram_status", "payment_gateway_status"]
    fieldsets = (
        ("برند و ظاهر", {
            "fields": ("brand_name", "logo", "primary_color", "secondary_color", "accent_color"),
        }),
        ("صفحه اصلی", {
            "fields": ("hero_title", "hero_subtitle"),
        }),
        ("تماس با ما", {
            "fields": (
                "contact_eyebrow", "contact_title", "contact_description", "contact_location_title",
                "phone", "whatsapp", "email", "instagram", "telegram",
                "address", "working_hours", "map_embed_url",
            ),
            "description": "متن، تلفن، واتساپ، ایمیل، آدرس، ساعت کاری و نقشه بخش تماس سایت از همین قسمت مدیریت می‌شود.",
        }),
        ("تلگرام و اعلان اپراتور", {
            "fields": (
                "telegram_operator_enabled", "telegram_operator_bot_token",
                "telegram_operator_chat_id", "operator_alert_emails", "telegram_status",
            ),
            "description": "برای سفارش، قیمت‌گذاری و پیام جدید پشتیبانی. Environment در صورت تعریف، اولویت دارد.",
        }),
        ("پرداخت", {
            "fields": (
                "payment_card_number", "payment_card_holder", "default_deposit_percent",
                "payment_gateway_status",
            ),
            "description": "تنظیمات کامل و امن زرین‌پال، از جمله شناسه پذیرنده، مبلغ، واحد و حالت تست، در صفحه اختصاصی راه‌اندازی درگاه انجام می‌شود.",
        }),
        ("SEO", {"fields": ("meta_title", "meta_description")}),
    )

    class Media:
        css = {"all": ("admin/phase49-admin-tabs.css",)}
        js = ("admin/phase49-admin-tabs.js",)

    def formfield_for_dbfield(self, db_field, request, **kwargs):
        formfield = super().formfield_for_dbfield(db_field, request, **kwargs)
        if db_field.name == "telegram_operator_bot_token" and formfield is not None:
            formfield.widget = forms.PasswordInput(render_value=True, attrs={"autocomplete": "new-password"})
        return formfield

    @admin.display(description="وضعیت آمادگی درگاه")
    def payment_gateway_status(self, obj):
        from .payment_gateways import gateway_configuration_status

        ready, reason = gateway_configuration_status(obj)
        if not ready:
            return format_html('<span style="color:#b91c1c;font-weight:700">آماده نیست</span><span> — {}</span>', reason)
        mode = "Sandbox" if bool(getattr(obj, "online_payment_sandbox", True)) else "حالت پذیرنده"
        return format_html('<span style="color:#15803d;font-weight:700">آماده اتصال</span><span> — {}</span>', mode)

    @admin.display(description="وضعیت تلگرام")
    def telegram_status(self, obj):
        if not obj or not obj.telegram_operator_enabled:
            return "غیرفعال"
        if obj.telegram_operator_bot_token and obj.telegram_operator_chat_id:
            return format_html('<span style="color:#15803d;font-weight:700">آماده تست</span>')
        return format_html('<span style="color:#b45309;font-weight:700">توکن یا Chat ID ناقص است</span>')

    def get_urls(self):
        return [
            path("payment-setup/", self.admin_site.admin_view(self.payment_setup_view), name="website_sitesetting_payment_setup"),
            path("test-telegram/", self.admin_site.admin_view(self.test_telegram_view), name="website_sitesetting_test_telegram"),
        ] + super().get_urls()

    def payment_setup_view(self, request):
        from django.shortcuts import redirect, render
        from .payment_gateways.registry import gateway_setup_status
        from .forms_payment_admin import ZarinPalAdminSettingsForm

        if not self.has_change_permission(request):
            from django.core.exceptions import PermissionDenied
            raise PermissionDenied
        setting = SiteSetting.objects.order_by("pk").first()
        existing_merchant = bool(setting and setting.online_payment_merchant_encrypted)
        initial = {
            "gateway_name": getattr(setting, "online_payment_title", "پرداخت امن آنلاین"),
            "description": getattr(setting, "online_payment_description", "درگاه پرداخت آنلاین زرین‌پال"),
            "minimum_toman": getattr(setting, "online_payment_minimum_toman", 1000),
            "maximum_toman": getattr(setting, "online_payment_maximum_toman", None),
            "currency": getattr(setting, "online_payment_currency", "IRT"),
            "fee_percent": getattr(setting, "online_payment_fee_percent", "1.00"),
            "enabled": bool(setting and setting.online_payment_enabled),
            "sandbox": getattr(setting, "online_payment_sandbox", True),
            "is_default": bool(setting and setting.online_payment_is_default),
        }
        form = ZarinPalAdminSettingsForm(
            request.POST or None,
            initial=initial,
            actor=request.user,
            existing_merchant=existing_merchant,
        )
        if request.method == "POST" and form.is_valid():
            if setting is None:
                setting = SiteSetting()
            previous = {
                name: getattr(setting, name)
                for name in (
                    "online_payment_title", "online_payment_description", "online_payment_minimum_toman",
                    "online_payment_maximum_toman", "online_payment_currency", "online_payment_fee_percent",
                    "online_payment_enabled", "online_payment_sandbox", "online_payment_is_default",
                    "online_payment_merchant_encrypted",
                )
            }
            values = form.cleaned_data
            setting.online_payment_title = values["gateway_name"]
            setting.online_payment_description = values["description"]
            setting.online_payment_minimum_toman = values["minimum_toman"]
            setting.online_payment_maximum_toman = values["maximum_toman"]
            setting.online_payment_currency = values["currency"]
            setting.online_payment_fee_percent = values["fee_percent"]
            setting.online_payment_enabled = values["enabled"]
            setting.online_payment_sandbox = values["sandbox"]
            setting.online_payment_is_default = values["is_default"]
            if values["clear_merchant_id"]:
                setting.online_payment_merchant_encrypted = ""
            elif values["merchant_id"]:
                try:
                    existing_merchant = setting.get_online_payment_merchant_id()
                except ImproperlyConfigured:
                    existing_merchant = ""
                if values["merchant_id"] != existing_merchant:
                    setting.set_online_payment_merchant_id(values["merchant_id"])
            setting.save()
            field_map = {
                "online_payment_title": "gateway_name", "online_payment_description": "description",
                "online_payment_minimum_toman": "minimum_toman", "online_payment_maximum_toman": "maximum_toman",
                "online_payment_currency": "currency", "online_payment_fee_percent": "fee_percent",
                "online_payment_enabled": "enabled", "online_payment_sandbox": "sandbox",
                "online_payment_is_default": "is_default",
            }
            changed_fields = [name for name, form_name in field_map.items() if previous[name] != getattr(setting, name)]
            if previous["online_payment_merchant_encrypted"] != setting.online_payment_merchant_encrypted:
                changed_fields.append("شناسه پذیرنده تغییر/حذف شد")
            self.log_change(request, setting, {"changed": {"fields": changed_fields}})
            self.message_user(request, "تنظیمات درگاه ذخیره شد. شناسه پذیرنده به‌صورت رمز‌شده نگهداری می‌شود.", level=messages.SUCCESS)
            return redirect("admin:website_sitesetting_payment_setup")
        context = {
            **self.admin_site.each_context(request),
            "title": "تنظیمات درگاه پرداخت زرین‌پال",
            "setup": gateway_setup_status(setting),
            "form": form,
            "merchant_mask": gateway_setup_status(setting).get("merchant_mask", "ثبت نشده"),
            "merchant_configured": gateway_setup_status(setting).get("merchant_configured", False),
            "site_settings_url": reverse("admin:website_sitesetting_changelist"),
            "opts": self.model._meta,
        }
        return render(request, "admin/website/sitesetting/payment_setup.html", context)

    def test_telegram_view(self, request):
        if not self.has_change_permission(request):
            from django.core.exceptions import PermissionDenied
            raise PermissionDenied
        from django.shortcuts import redirect
        from store.operator_notifications import send_telegram_message
        sent, error = send_telegram_message("✅ پیام آزمایشی 3DPrintHub: اتصال تلگرام پنل مدیریت برقرار است.")
        if sent:
            self.message_user(request, "پیام آزمایشی تلگرام با موفقیت ارسال شد.", level=messages.SUCCESS)
        else:
            self.message_user(request, f"ارسال تلگرام ناموفق بود: {error}", level=messages.ERROR)
        row = SiteSetting.objects.first()
        return redirect("admin:website_sitesetting_change", row.pk) if row else redirect("admin:website_sitesetting_changelist")


@admin.register(Material)
class MaterialAdmin(admin.ModelAdmin):
    list_display = [
        "name",
        "price_per_kg",
        "price_per_gram",
        "strength",
        "heat_resistance",
        "flexibility",
        "chemical_resistance",
        "printability",
        "is_active",
        "sort_order",
    ]
    list_editable = ["price_per_kg", "is_active", "sort_order"]
    search_fields = ["name", "catalog_description", "main_usage", "sample_parts"]
    fieldsets = (
        (
            "هویت و SEO متریال",
            {
                "fields": (
                    "name",
                    "catalog_description",
                    "main_usage",
                    "sample_parts",
                    "is_active",
                    "sort_order",
                )
            },
        ),
        (
            "قیمت و موجودی",
            {
                "fields": (
                    "price_per_kg",
                    "default_roll_weight_grams",
                    "default_purchase_price_per_roll",
                    "sale_price_per_gram",
                    "print_hourly_rate_toman",
                    "supervision_hourly_rate_toman",
                    "reorder_threshold_grams",
                    "track_filament_inventory",
                )
            },
        ),
        (
            "ویژگی‌های فنی",
            {
                "fields": (
                    "strength",
                    "heat_resistance",
                    "flexibility",
                    "chemical_resistance",
                    "printability",
                )
            },
        ),
        (
            "قیمت‌گذاری بازار / مرجع",
            {
                "classes": ("collapse",),
                "fields": (
                    "market_pricing_enabled",
                    "bambu_product_url",
                    "bambu_variant_hint",
                    "bambu_reference_weight_grams",
                    "market_import_cost_percent",
                    "market_margin_percent",
                    "market_bambu_usd_price",
                    "market_fx_daily_high_toman",
                    "market_cost_price_per_gram",
                    "market_sale_price_per_gram",
                    "market_price_updated_at",
                ),
            },
        ),
    )


@admin.register(IndustryRecommendation)
class IndustryRecommendationAdmin(admin.ModelAdmin):
    list_display = ["industry", "recommended_materials", "sort_order"]
    list_editable = ["sort_order"]
    search_fields = ["industry", "recommended_materials"]


@admin.register(PartRecommendation)
class PartRecommendationAdmin(admin.ModelAdmin):
    list_display = ["part_name", "best_material", "sort_order"]
    list_editable = ["sort_order"]
    search_fields = ["part_name", "best_material"]


@admin.register(PortfolioItem)
class PortfolioItemAdmin(admin.ModelAdmin):
    list_display = ["title", "category", "material", "industry", "is_featured", "is_active", "created_at"]
    list_editable = ["is_featured", "is_active"]
    search_fields = ["title", "description", "material", "industry"]
    list_filter = ["category", "material", "industry", "is_active"]


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ["customer_name", "company_name", "rating", "is_active", "created_at"]
    list_editable = ["is_active"]
    search_fields = ["customer_name", "company_name", "text"]


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ["title", "base_price", "delivery_time", "materials", "colors", "is_active"]
    list_editable = ["is_active"]
    search_fields = ["title", "description", "materials", "colors"]


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ["question", "is_active", "sort_order"]
    list_editable = ["is_active", "sort_order"]


class _SecureOrderImageFileValue:
    def __init__(self, value, url):
        self.value = value
        self.url = url

    def __str__(self):
        return str(self.value)


class SecureOrderImageClearableFileInput(forms.ClearableFileInput):

    def get_context(self, name, value, attrs):
        context = super().get_context(name, value, attrs)
        instance = getattr(value, "instance", None)
        if instance is not None and getattr(instance, "pk", None):
            kind = {
                "orderimage": "order",
                "orderreferencephoto": "reference",
            }.get(instance._meta.model_name)
            if kind:
                preview_url = reverse(
                    "website:order_image_preview", args=[kind, instance.pk]
                )
                context["widget"]["value"] = _SecureOrderImageFileValue(value, preview_url)
        return context


def _order_admin_thumbnail(image_url, alt_text="پیش‌نمایش"):
    return format_html(
        '<img src="{}" class="admin-order-thumb" alt="{}" style="display:block;width:120px;height:120px;max-width:100%;object-fit:contain;background:#f3f4f6;border-radius:4px">',
        image_url,
        alt_text,
    )


class OrderImageInline(admin.TabularInline):
    model = OrderImage
    extra = 0
    fields = ("image_preview", "image")
    readonly_fields = ("image_preview",)
    formfield_overrides = {models.ImageField: {"widget": SecureOrderImageClearableFileInput}}

    @admin.display(description="پیش‌نمایش")
    def image_preview(self, obj):
        if not obj or not obj.image:
            return "-"
        preview_url = reverse("website:order_image_preview", args=["order", obj.pk])
        return format_html('<a href="{}" target="_blank" rel="noopener noreferrer">{}</a>', preview_url, _order_admin_thumbnail(preview_url))


class QuoteInline(admin.StackedInline):
    model = Quote
    extra = 1
    max_num = 1
    fields = [
        "filament_offer", "material", "print_quality",
        "weight_grams", "support_weight_grams", "support_cost_multiplier",
        "print_time_minutes",
        "print_time_scope",
        "machine_hourly_rate",
        "assembly_fee_per_unit", "labor_fee",
        "design_fee",
        "post_processing_fee",
        "shipping_fee",
        "discount",
        "customer_note",
        "admin_note",
        "status",
        "valid_until",
        "deposit_percent",
        "price_preview", "pricing_snapshot_at", "pricing_snapshot_total",
    ]

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "filament_offer":
            from .quote_catalog_offer import available_filament_offers, format_filament_offer
            kwargs["queryset"] = available_filament_offers()
            formfield = super().formfield_for_foreignkey(db_field, request, **kwargs)
            formfield.label_from_instance = format_filament_offer
            return formfield
        return super().formfield_for_foreignkey(db_field, request, **kwargs)

    readonly_fields = ["price_preview", "pricing_snapshot_at", "pricing_snapshot_total"]

    def get_readonly_fields(self, request, obj=None):
        fields = list(super().get_readonly_fields(request, obj))
        if obj and obj.pk and Quote.objects.filter(order=obj, pricing_snapshot_at__isnull=False).exists():
            fields += ["filament_offer", "material", "print_quality", "weight_grams", "support_weight_grams",
                       "support_cost_multiplier", "assembly_fee_per_unit", "print_time_minutes",
                       "print_time_scope", "machine_hourly_rate", "labor_fee", "design_fee",
                       "post_processing_fee", "shipping_fee", "discount"]
        return fields

    def price_preview(self, obj):
        if not obj or not obj.pk:
            return "بعد از ذخیره پیش‌فاکتور محاسبه می‌شود."

        html = f"""
        <div style="line-height:2">
            <strong>هزینه متریال:</strong> {obj.material_cost:,} تومان<br>
            <strong>مبنای محاسبه زمان:</strong> {obj.get_print_time_scope_display()}<br>
            <strong>زمان قابل محاسبه دستگاه:</strong> {obj.total_billable_machine_minutes:,} دقیقه<br>
            <strong>هزینه دستگاه:</strong> {obj.machine_cost:,} تومان<br>
            <strong>نظارت بر چاپ:</strong> {obj.supervision_cost:,} تومان<br>
            <strong>پیش‌گرم فیلامنت:</strong> {obj.preheat_cost:,} تومان<br>
            <strong>مونتاژ:</strong> {obj.assembly_cost:,} تومان<br>
            <strong>تعدیل گردکردن دسکتاپ:</strong> {obj.offer_rounding_adjustment:,} تومان<br>
            <strong>جمع قبل از تخفیف:</strong> {obj.subtotal:,} تومان<br>
            <strong>مبلغ نهایی:</strong> <span style="color:#0a7;font-weight:bold">{obj.total_price:,} تومان</span>
        </div>
        """
        return mark_safe(html)

    price_preview.short_description = "محاسبه قیمت"


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    from .order_finance_admin import ManagedOrderAdminForm
    form = ManagedOrderAdminForm
    change_form_template = "admin/website/order/change_form.html"

    def change_view(self, request, object_id, form_url="", extra_context=None):
        from .order_finance_admin import order_finance_summary
        from .service_delivery_admin import order_delivery_summary
        from .service_adjustment_admin import order_adjustments_summary
        obj = self.get_object(request, object_id)
        context = dict(extra_context or {})
        context["order_finance_panel"] = order_finance_summary(obj) if obj else ""
        context["order_delivery_panel"] = order_delivery_summary(obj) if obj else ""
        context["order_adjustments_panel"] = order_adjustments_summary(obj) if obj else ""
        return super().change_view(request, object_id, form_url, extra_context=context)

    def get_urls(self):
        from .order_finance_admin import record_manual_receipt_view
        from .service_delivery_admin import record_service_delivery_view
        from .service_adjustment_admin import (
            issue_service_credit_note_view, request_service_refund_view,
            complete_service_refund_view,
        )
        return [
            path("<int:order_id>/issue-credit-note/", self.admin_site.admin_view(
                lambda request, order_id: issue_service_credit_note_view(self, request, order_id)
            ), name="website_order_issue_credit_note"),
            path("<int:order_id>/request-refund/", self.admin_site.admin_view(
                lambda request, order_id: request_service_refund_view(self, request, order_id)
            ), name="website_order_request_refund"),
            path("<int:order_id>/complete-refund/<int:refund_id>/", self.admin_site.admin_view(
                lambda request, order_id, refund_id: complete_service_refund_view(self, request, order_id, refund_id)
            ), name="website_order_complete_refund"),
            path("<int:order_id>/record-delivery/", self.admin_site.admin_view(
                lambda request, order_id: record_service_delivery_view(self, request, order_id)
            ), name="website_order_record_delivery"),
            path("<int:order_id>/record-receipt/", self.admin_site.admin_view(
                lambda request, order_id: record_manual_receipt_view(self, request, order_id)
            ), name="website_order_record_receipt"),
        ] + super().get_urls()

    @admin.display(description="حساب مالی / سوابق دریافت")
    def finance_summary(self, obj):
        from .order_finance_admin import order_finance_summary
        return order_finance_summary(obj)

    @admin.display(description="ارسال / تحویل مشتری")
    def delivery_summary(self, obj):
        from .service_delivery_admin import order_delivery_summary
        return order_delivery_summary(obj)

    list_display = [
        "first_name",
        "last_name",
        "phone",
        "customer",
        "service_type",
        "material",
        "quantity",
        "status",
        "created_at",
        "quote_link",
    ]
    # Finance state is ledger-driven; do not allow list-edit 'paid' without a receipt.
    list_editable = []
    search_fields = ["first_name", "last_name", "phone", "description"]
    list_filter = ["status", "service_type", "material", "customer", "created_at"]
    readonly_fields = ["public_token", "quote_link", "customer_summary", "technical_preview", "media_gallery"]

    def get_readonly_fields(self, request, obj=None):
        fields = list(super().get_readonly_fields(request, obj))
        if obj and Quote.objects.filter(order=obj, pricing_snapshot_at__isnull=False).exists():
            fields += ["material", "quantity"]
        return fields

    def has_delete_permission(self, request, obj=None):
        if obj and Quote.objects.filter(order=obj, payments__isnull=False).exists():
            return False
        return super().has_delete_permission(request, obj)

    inlines = [OrderImageInline, QuoteInline]
    fieldsets = (
        ("اطلاعات سفارش", {"fields": (
            "customer", "first_name", "last_name", "phone", "service_type", "material",
            "color", "quantity", "description", "status", "public_token", "quote_link",
        )}),
        ("مشخصات فنی و مستندات", {"fields": ("customer_summary", "technical_preview", "media_gallery")}),
    )

    @admin.display(description="خلاصه مشتری")
    def customer_summary(self, obj):
        if not obj or not obj.pk:
            return "-"
        customer = obj.customer
        account = "بدون حساب کاربری"
        if customer:
            account = customer.get_full_name() or customer.email or customer.get_username()
        return format_html(
            '<div class="admin-summary-grid"><div><small>حساب</small><strong>{}</strong></div><div><small>نام سفارش‌دهنده</small><strong>{} {}</strong></div><div><small>تماس</small><strong>{}</strong></div><div><small>وضعیت</small><strong>{}</strong></div></div>',
            account, obj.first_name, obj.last_name, obj.phone, obj.get_status_display(),
        )

    @admin.display(description="مشخصات فنی ثبت‌شده")
    def technical_preview(self, obj):
        if not obj or not obj.pk or not hasattr(obj, "intake_detail"):
            return "برای این سفارش اطلاعات فنی تکمیلی ثبت نشده است."
        d = obj.intake_detail
        contacts = [label for enabled, label in [
            (d.contact_with_gasoline, "بنزین"), (d.contact_with_oil, "روغن"),
            (d.contact_with_grease, "گریس"), (d.contact_with_water, "آب/رطوبت"),
            (d.contact_with_chemicals, "مواد شیمیایی"),
        ] if enabled]
        temperature = "ثبت نشده"
        if d.operating_temperature_min is not None or d.operating_temperature_max is not None:
            temperature = f"{d.operating_temperature_min or '—'} تا {d.operating_temperature_max or '—'} درجه"
        return format_html(
            '<div class="admin-technical-card"><div><small>نوع درخواست</small><strong>{}</strong></div><div><small>محیط</small><strong>{}</strong></div><div><small>تماس با مواد</small><strong>{}</strong></div><div><small>دمای کاری</small><strong>{}</strong></div><div class="wide"><small>ابعاد دقیق</small><p>{}</p></div><div class="wide"><small>خواص مورد انتظار</small><p>{}</p></div><div class="wide"><small>محل نصب و بارگذاری</small><p>{}</p></div></div>',
            d.get_request_mode_display(), d.get_usage_environment_display(), ", ".join(contacts) or "موردی اعلام نشده",
            temperature, d.exact_dimensions or "—", d.required_properties or "—",
            " | ".join(filter(None, [d.installation_location, d.load_conditions, d.dimensional_tolerance])) or "—",
        )

    @admin.display(description="پیش‌نمایش تصاویر و مدارک")
    def media_gallery(self, obj):
        if not obj or not obj.pk:
            return "-"
        cards = []
        for image in obj.images.all():
            preview_url = reverse("website:order_image_preview", args=["order", image.pk])
            cards.append(format_html('<a class="admin-media-card" href="{}" target="_blank" rel="noopener noreferrer">{}<span>تصویر سفارش</span></a>', preview_url, _order_admin_thumbnail(preview_url, "تصویر سفارش")))
        for image in obj.reference_photos.all():
            preview_url = reverse("website:order_image_preview", args=["reference", image.pk])
            cards.append(format_html('<a class="admin-media-card" href="{}" target="_blank" rel="noopener noreferrer">{}<span>{}</span></a>', preview_url, _order_admin_thumbnail(preview_url, image.get_view_type_display()), image.get_view_type_display()))
        for attachment in obj.attachments.all():
            download_url = reverse("website:order_attachment_download", args=[attachment.public_token])
            preview_url = reverse("website:order_attachment_preview", args=[attachment.public_token])
            if attachment.is_image:
                cards.append(format_html(
                    '<a class="admin-media-card" href="{}" target="_blank" rel="noopener noreferrer">{}<span>{}</span><small>{}</small></a>',
                    preview_url, _order_admin_thumbnail(preview_url, attachment.original_name), attachment.original_name, attachment.size_label,
                ))
            elif attachment.is_pdf:
                cards.append(format_html(
                    '<a class="admin-media-card admin-media-card--file admin-media-card--pdf" href="{}" target="_blank"><i class="ri-file-pdf-2-line"></i><span>{}</span><small>PDF · {}</small></a>',
                    preview_url, attachment.original_name, attachment.size_label,
                ))
            else:
                cards.append(format_html(
                    '<a class="admin-media-card admin-media-card--file" href="{}"><i class="ri-file-download-line"></i><span>{}</span><small>{}</small></a>',
                    download_url, attachment.original_name, attachment.size_label,
                ))
        if not cards:
            return "هیچ تصویر یا مدرکی ثبت نشده است."
        return format_html(
            '<div class="admin-media-gallery" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(120px,1fr));gap:8px;max-height:480px;overflow-y:auto;align-items:start">{}</div>',
            mark_safe("".join(str(card) for card in cards)),
        )

    def get_queryset(self, request):
        return super().get_queryset(request).select_related("customer", "material").prefetch_related("images", "reference_photos", "attachments")

    def quote_link(self, obj):
        if not obj or not obj.public_token:
            return "-"

        url = obj.get_quote_url()
        return format_html(
            '<a href="{}" target="_blank">مشاهده لینک پیش‌فاکتور مشتری</a>',
            url
        )

    quote_link.short_description = "لینک پیش‌فاکتور"


@admin.register(Quote)
class QuoteAdmin(admin.ModelAdmin):
    list_display = [
        "order",
        "material",
        "weight_grams",
        "print_time_minutes",
        "print_time_scope",
        "machine_hourly_rate",
        "status",
        "total_price_display",
        "created_at",
        "price_tolerance_percent",
    ]
    list_filter = ["status", "material", "created_at"]
    search_fields = ["order__first_name", "order__last_name", "order__phone"]
    readonly_fields = [
        "material_cost_display", "machine_cost_display",
        "supervision_cost_display", "preheat_cost_display", "assembly_cost_display",
        "rounding_adjustment_display", "subtotal_display", "total_price_display", "pricing_snapshot_at", "pricing_snapshot_total",
    ]

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "filament_offer":
            from .quote_catalog_offer import available_filament_offers, format_filament_offer
            kwargs["queryset"] = available_filament_offers()
            formfield = super().formfield_for_foreignkey(db_field, request, **kwargs)
            formfield.label_from_instance = format_filament_offer
            return formfield
        return super().formfield_for_foreignkey(db_field, request, **kwargs)

    fieldsets = (
        ("اطلاعات سفارش و فیلامنت قابل ارائه", {
            "fields": ("order", "filament_offer", "material", "print_quality",
                       "status", "valid_until", "deposit_percent")
        }),
        ("محاسبات قیمت", {
            "fields": (
                "weight_grams", "support_weight_grams", "support_cost_multiplier",
                "print_time_minutes", "print_time_scope",
                "machine_hourly_rate", "assembly_fee_per_unit", "labor_fee",
                "design_fee",
                "post_processing_fee",
                "shipping_fee",
                "discount",
            )
        }),
        ("نتیجه محاسبه", {
            "fields": (
                "material_cost_display", "machine_cost_display",
                "supervision_cost_display", "preheat_cost_display", "assembly_cost_display",
                "rounding_adjustment_display", "subtotal_display", "total_price_display",
                "pricing_snapshot_at", "pricing_snapshot_total",
            )
        }),
        ("توضیحات", {
            "fields": ("customer_note", "admin_note")
        }),
    )

    def get_readonly_fields(self, request, obj=None):
        fields = list(super().get_readonly_fields(request, obj))
        if obj and obj.pk and obj.pricing_snapshot_at is not None:
            fields += ["order", "filament_offer", "material", "print_quality",
                       "weight_grams", "support_weight_grams", "support_cost_multiplier",
                       "print_time_minutes", "print_time_scope", "machine_hourly_rate",
                       "assembly_fee_per_unit", "labor_fee", "design_fee",
                       "post_processing_fee", "shipping_fee", "discount"]
        return fields

    def has_delete_permission(self, request, obj=None):
        if obj and obj.payments.exists():
            return False
        return super().has_delete_permission(request, obj)

    class Media:
        css = {"all": ("admin/phase49-admin-tabs.css",)}
        js = ("admin/phase49-admin-tabs.js",)

    def material_cost_display(self, obj):
        return f"{obj.material_cost:,} تومان"

    def machine_cost_display(self, obj):
        return f"{obj.machine_cost:,} تومان"

    def supervision_cost_display(self, obj):
        return f"{obj.supervision_cost:,} تومان"

    def preheat_cost_display(self, obj):
        return f"{obj.preheat_cost:,} تومان"

    def assembly_cost_display(self, obj):
        return f"{obj.assembly_cost:,} تومان"

    def rounding_adjustment_display(self, obj):
        return f"{obj.offer_rounding_adjustment:,} تومان"

    def subtotal_display(self, obj):
        return f"{obj.subtotal:,} تومان"

    def total_price_display(self, obj):
        return f"{obj.total_price:,} تومان"

    material_cost_display.short_description = "هزینه متریال"
    machine_cost_display.short_description = "هزینه دستگاه"
    supervision_cost_display.short_description = "هزینه نظارت"
    preheat_cost_display.short_description = "هزینه پیش‌گرم"
    assembly_cost_display.short_description = "مونتاژ"
    rounding_adjustment_display.short_description = "تعدیل گردکردن دسکتاپ"
    subtotal_display.short_description = "جمع قبل از تخفیف"
    total_price_display.short_description = "مبلغ نهایی"


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ["quote", "payment_kind", "amount", "method", "provider", "status", "provider_status_code", "ref_id", "receipt_preview", "created_at", "paid_at"]
    list_filter = ["status", "method", "provider", "payment_kind", "created_at"]
    search_fields = ["quote__order__phone", "quote__order__first_name", "quote__order__last_name", "authority", "ref_id", "note"]
    readonly_fields = [
        "idempotency_key", "callback_token", "authority", "ref_id", "gateway_amount", "gateway_currency",
        "checkout_url", "provider_status_code", "provider_message", "request_payload", "raw_response",
        "callback_payload", "client_ip", "user_agent", "initiated_at", "callback_received_at", "verified_at",
        "failed_at", "retry_count", "receipt_preview", "created_at", "updated_at", "paid_at", "status",
    ]
    actions = ["mark_selected_paid", "mark_selected_failed"]

    def has_add_permission(self, request):
        # All payment records must be created through the protected receipt/gateway flow.
        return False

    def has_delete_permission(self, request, obj=None):
        # Retain the financial receipt history, including failed and pending attempts.
        return False

    def get_readonly_fields(self, request, obj=None):
        fields = list(super().get_readonly_fields(request, obj))
        if obj:
            fields += ["quote", "amount", "payment_kind", "method", "provider", "receipt_image"]
        return fields

    @admin.display(description="رسید")
    def receipt_preview(self, obj):
        if obj and obj.receipt_image:
            url = reverse("website:payment_receipt_admin", args=[obj.pk])
            return format_html('<a href="{}" target="_blank">مشاهده رسید خصوصی</a>', url)
        return "—"

    @admin.action(description="تأیید پرداخت‌های انتخاب‌شده")
    def mark_selected_paid(self, request, queryset):
        eligible_ids = list(queryset.filter(
            method__in=["bank_transfer", "pos", "cash"],
            status__in=["pending", "awaiting_review"],
        ).values_list("pk", flat=True))
        skipped = queryset.exclude(pk__in=eligible_ids).count()
        for payment in Payment.objects.filter(pk__in=eligible_ids):
            payment.mark_paid(
                ref_id=payment.ref_id,
                provider_message="تأیید دستی واحد مالی",
                metadata={
                    "review_source": "admin_manual",
                    "reviewed_by_user_id": request.user.pk,
                },
            )
        if skipped:
            self.message_user(request, "تراکنش‌های درگاه فقط با Verify بانکی تأیید می‌شوند و وضعیت‌های غیرمجاز تغییر نکردند.", level=messages.WARNING)

    @admin.action(description="رد پرداخت‌های انتخاب‌شده")
    def mark_selected_failed(self, request, queryset):
        queryset.exclude(status="paid").update(status="failed")


@admin.register(PaymentLedgerEntry)
class PaymentLedgerEntryAdmin(admin.ModelAdmin):
    list_display = ["quote", "payment", "entry_type", "direction", "amount", "currency", "provider_ref", "created_at"]
    list_filter = ["entry_type", "direction", "currency", "created_at"]
    search_fields = ["quote__order__phone", "payment__authority", "payment__ref_id", "provider_ref", "event_key"]
    readonly_fields = [
        "quote", "payment", "entry_type", "direction", "amount", "currency", "event_key",
        "provider_ref", "description", "metadata", "created_at",
    ]

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(ServiceCreditNote)
class ServiceCreditNoteAdmin(admin.ModelAdmin):
    list_display = ("reference", "quote", "amount", "issued_by", "created_at")
    search_fields = ("reference", "quote__order__phone", "reason")
    readonly_fields = ("reference", "quote", "amount", "reason", "issued_by", "created_at")

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(ServiceRefund)
class ServiceRefundAdmin(admin.ModelAdmin):
    list_display = ("quote", "original_payment", "amount", "method", "status",
                    "payout_reference", "requested_by", "completed_by", "created_at")
    list_filter = ("status", "method")
    search_fields = ("quote__order__phone", "payout_reference", "reason")
    readonly_fields = ("quote", "original_payment", "amount", "method", "reason",
                       "request_key", "status", "payout_reference", "requested_by",
                       "completed_by", "completed_at", "cancellation_reason",
                       "ledger_entry", "created_at")

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(ServiceOrderDelivery)
class ServiceOrderDeliveryAdmin(admin.ModelAdmin):
    list_display = ("order", "shipping_method", "status", "tracking_code", "recipient_name",
                    "recorded_by", "shipped_at", "delivered_at")
    list_filter = ("status", "shipping_method")
    search_fields = ("order__phone", "order__first_name", "tracking_code", "recipient_name")
    readonly_fields = ("order", "shipping_method", "status", "tracking_code", "recipient_name",
                       "recipient_address", "note", "recorded_by", "shipped_at", "delivered_at",
                       "created_at", "updated_at")

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


from django.contrib import admin

# =========================
# =========================

# BEGIN PHASE 4 SEO ADMIN
from .models import SEOSettings
@admin.register(SEOSettings)
class SEOSettingsAdmin(admin.ModelAdmin):
    fieldsets=(("تنظیمات اصلی",{"fields":("site_name","site_url","default_meta_title","default_meta_description","default_og_image")}), ("اسکیما سازمان و فروشنده",{"fields":("organization_name","organization_logo","organization_phone","organization_email","street_address","address_locality","address_region","organization_postal_code","country_code","same_as","merchant_return_days","shipping_rate","handling_min_days","handling_max_days","transit_min_days","transit_max_days")}), ("موتورهای جستجو",{"fields":("google_site_verification","bing_site_verification","allow_search_indexing","twitter_card","robots_extra")}),)
    list_display=("site_name","site_url","allow_search_indexing","updated_at")
    def has_add_permission(self,request): return not SEOSettings.objects.exists()
    def has_delete_permission(self,request,obj=None): return False
# END PHASE 4 SEO ADMIN

# BEGIN PHASE 5 LOCATION ADMIN
from .models import IranProvince, IranCounty, IranCity

@admin.register(IranProvince)
class IranProvinceAdmin(admin.ModelAdmin):
    list_display = ("name", "code", "is_active", "sort_order")
    list_editable = ("is_active", "sort_order")
    search_fields = ("name", "code")

@admin.register(IranCounty)
class IranCountyAdmin(admin.ModelAdmin):
    list_display = ("name", "province", "code", "is_active")
    list_filter = ("province", "is_active")
    search_fields = ("name", "province__name", "code")

@admin.register(IranCity)
class IranCityAdmin(admin.ModelAdmin):
    list_display = ("name", "county", "province", "district_name", "is_active")
    list_filter = ("province", "county", "is_active")
    search_fields = ("name", "county__name", "province__name", "division_code")
# END PHASE 5 LOCATION ADMIN

# BEGIN MATERIAL INVENTORY PHASE 8 ADMIN
from django.utils.html import format_html as _phase8_format_html
from store.models import FilamentSpool


class Phase8FilamentSpoolInline(admin.TabularInline):
    model = FilamentSpool
    fk_name = "material"
    extra = 0
    fields = [
        "code", "brand", "color_name", "nominal_weight_grams", "remaining_weight_grams",
        "purchase_price", "cost_per_gram_snapshot", "sale_price_per_gram_snapshot", "status", "location",
    ]
    readonly_fields = ["code", "cost_per_gram_snapshot"]
    show_change_link = True


def _phase8_stock_grams(self, obj):
    return f"{obj.current_stock_grams:,.2f} گرم"
_phase8_stock_grams.short_description = "موجودی وزنی"


def _phase8_roll_count(self, obj):
    return obj.current_roll_count
_phase8_roll_count.short_description = "رول موجود"


def _phase8_reorder(self, obj):
    if not obj.track_filament_inventory:
        return "کنترل غیرفعال"
    if obj.needs_reorder:
        return mark_safe('<strong style="color:#b91c1c">نیاز به سفارش</strong>')
    return mark_safe('<strong style="color:#15803d">موجودی کافی</strong>')
_phase8_reorder.short_description = "وضعیت سفارش مجدد"


MaterialAdmin._phase8_stock_grams = _phase8_stock_grams
MaterialAdmin._phase8_roll_count = _phase8_roll_count
MaterialAdmin._phase8_reorder = _phase8_reorder
for _field in [
    "default_roll_weight_grams", "default_purchase_price_per_roll", "sale_price_per_gram",
    "track_filament_inventory", "_phase8_stock_grams", "_phase8_roll_count", "_phase8_reorder",
]:
    if _field not in MaterialAdmin.list_display:
        MaterialAdmin.list_display = list(MaterialAdmin.list_display) + [_field]
if Phase8FilamentSpoolInline not in getattr(MaterialAdmin, "inlines", []):
    MaterialAdmin.inlines = list(getattr(MaterialAdmin, "inlines", [])) + [Phase8FilamentSpoolInline]
# END MATERIAL INVENTORY PHASE 8 ADMIN

# BEGIN PHASE 10 ORDER INTAKE MODEL VAULT AND MATERIAL ADMIN
from django.contrib import admin, messages
from django.urls import reverse as _phase10_reverse
from django.utils.html import format_html as _phase10_format_html

from .models import CustomerReusableModel, Material, Order, OrderIntakeDetail, OrderReferencePhoto


class Phase10OrderIntakeInline(admin.StackedInline):
    model = OrderIntakeDetail
    extra = 0
    max_num = 1
    can_delete = False
    fieldsets = (
        ("نوع درخواست", {"fields": ("request_mode", "reusable_model", "ready_catalog_asset_id")}),
        ("شرایط کارکرد", {"fields": ("usage_environment", "contact_with_gasoline", "contact_with_oil", "contact_with_grease", "contact_with_water", "contact_with_chemicals", "chemical_details", "operating_temperature_min", "operating_temperature_max")}),
        ("نیاز فنی", {"fields": ("required_properties", "exact_dimensions", "installation_location", "load_conditions", "dimensional_tolerance")}),
        ("نمونه و توضیحات", {"fields": ("has_physical_sample", "sample_delivery_method", "extra_notes")}),
    )


class Phase10OrderReferencePhotoInline(admin.TabularInline):
    model = OrderReferencePhoto
    extra = 0
    fields = ("preview", "view_type", "image", "note", "created_at")
    readonly_fields = ("preview", "created_at")
    formfield_overrides = {models.ImageField: {"widget": SecureOrderImageClearableFileInput}}

    @admin.display(description="پیش‌نمایش")
    def preview(self, obj):
        if not obj or not obj.image:
            return "-"
        preview_url = _phase10_reverse("website:order_image_preview", args=["reference", obj.pk])
        return _phase10_format_html('<a href="{}" target="_blank" rel="noopener noreferrer">{}</a>', preview_url, _order_admin_thumbnail(preview_url, obj.get_view_type_display()))


_phase10_order_admin = admin.site._registry.get(Order)
if _phase10_order_admin is not None:
    _existing_inlines = list(getattr(_phase10_order_admin, "inlines", ()))
    for _inline in (Phase10OrderIntakeInline, Phase10OrderReferencePhotoInline):
        if _inline not in _existing_inlines:
            _existing_inlines.append(_inline)
    _phase10_order_admin.inlines = tuple(_existing_inlines)


@admin.register(CustomerReusableModel)
class CustomerReusableModelAdmin(admin.ModelAdmin):
    list_display = ("display_name", "customer", "internal_code", "file_available", "source_kind", "available_for_reorder", "last_ordered_at", "updated_at")
    list_filter = ("source_kind", "available_for_reorder", "file_format", "material_hint")
    search_fields = ("display_name", "internal_code", "customer__username", "customer__first_name", "customer__last_name", "admin_note")
    raw_id_fields = ("customer", "source_order", "material_hint")
    readonly_fields = ("public_token", "file_available", "staff_download_link", "created_at", "updated_at", "last_ordered_at")
    fieldsets = (
        ("مالک و شناسایی", {"fields": ("customer", "source_order", "source_kind", "display_name", "internal_code", "public_token")}),
        ("فایل کاملاً خصوصی", {"fields": ("model_file", "file_format", "version", "file_available", "staff_download_link"), "description": "فایل خارج از Media عمومی ذخیره می‌شود. مشتری فقط نام مدل و موجودبودن فایل را می‌بیند."}),
        ("اطلاعات سفارش مجدد", {"fields": ("material_hint", "default_color", "default_quantity", "last_known_weight_grams", "last_known_print_minutes", "available_for_reorder")}),
        ("توضیحات", {"fields": ("customer_note", "admin_note")}),
        ("زمان‌ها", {"fields": ("last_ordered_at", "created_at", "updated_at"), "classes": ("collapse",)}),
    )

    @admin.display(description="وضعیت فایل", boolean=True)
    def file_available(self, obj):
        return obj.file_is_available

    @admin.display(description="دریافت مخصوص ادمین")
    def staff_download_link(self, obj):
        if not obj or not obj.pk or not obj.model_file:
            return "-"
        url = _phase10_reverse("website:private_model_download", args=[obj.public_token])
        return _phase10_format_html('<a class="button" href="{}">دریافت فایل خصوصی</a>', url)


@admin.register(OrderIntakeDetail)
class OrderIntakeDetailAdmin(admin.ModelAdmin):
    list_display = ("order", "request_mode", "usage_environment", "reusable_model", "has_physical_sample", "updated_at")
    list_filter = ("request_mode", "usage_environment", "contact_with_gasoline", "contact_with_oil", "contact_with_grease", "has_physical_sample")
    search_fields = ("order__phone", "order__first_name", "order__last_name", "exact_dimensions", "required_properties")
    raw_id_fields = ("order", "reusable_model")


@admin.register(OrderReferencePhoto)
class OrderReferencePhotoAdmin(admin.ModelAdmin):
    list_display = ("thumbnail", "order", "view_type", "created_at")
    formfield_overrides = {models.ImageField: {"widget": SecureOrderImageClearableFileInput}}

    @admin.display(description="تصویر")
    def thumbnail(self, obj):
        if not obj.image:
            return "-"
        preview_url = _phase10_reverse("website:order_image_preview", args=["reference", obj.pk])
        return _phase10_format_html('<a href="{}" target="_blank"><img src="{}" class="admin-order-thumb" alt="پیش‌نمایش"></a>', preview_url, preview_url)
    list_filter = ("view_type", "created_at")
    search_fields = ("order__phone", "order__first_name", "order__last_name", "note")
    raw_id_fields = ("order",)


@admin.action(description="بروزرسانی نرخ دلار و قیمت متریال‌های بازار")
def phase10_refresh_material_market_price(modeladmin, request, queryset):
    from store.market_pricing import refresh_fx_rates, refresh_material_market_prices
    try:
        refresh_fx_rates()
        snapshots, errors = refresh_material_market_prices(refresh_bambu=True)
        modeladmin.message_user(request, f"{len(snapshots)} قیمت متریال بروزرسانی شد؛ {len(errors)} خطا.")
        for error in errors[:5]:
            modeladmin.message_user(request, error, level=messages.WARNING)
    except Exception as exc:
        modeladmin.message_user(request, str(exc), level=messages.ERROR)


_phase10_material_admin = admin.site._registry.get(Material)
if _phase10_material_admin is not None:
    _actions = list(getattr(_phase10_material_admin, "actions", ()) or ())
    if phase10_refresh_material_market_price not in _actions:
        _actions.append(phase10_refresh_material_market_price)
    _phase10_material_admin.actions = tuple(_actions)

    _old_get_fieldsets = _phase10_material_admin.__class__.get_fieldsets
    if not getattr(_phase10_material_admin.__class__, "_phase10_fieldsets_patched", False):
        def _phase10_get_fieldsets(self, request, obj=None):
            fieldsets = list(_old_get_fieldsets(self, request, obj))
            names = {title for title, _data in fieldsets}
            if "قیمت زنده Bambu و دلار" not in names:
                fieldsets.append(("قیمت زنده Bambu و دلار", {
                    "fields": (
                        "market_pricing_enabled", "bambu_product_url", "bambu_variant_hint",
                        "bambu_reference_weight_grams", "market_import_cost_percent", "market_margin_percent",
                        "market_bambu_usd_price", "market_fx_daily_high_toman", "market_cost_price_per_gram",
                        "market_sale_price_per_gram", "market_price_updated_at",
                    ),
                    "description": "مشتری فقط قیمت فروش نهایی هر گرم را می‌بیند. قیمت دلاری، نرخ دلار و بهای محاسباتی فقط برای مدیر قابل مشاهده است.",
                }))
            return fieldsets
        _phase10_material_admin.__class__.get_fieldsets = _phase10_get_fieldsets
        _phase10_material_admin.__class__._phase10_fieldsets_patched = True
# END PHASE 10 ORDER INTAKE MODEL VAULT AND MATERIAL ADMIN

# BEGIN PHASE 14 PRESENTATION ADMIN
from .models import ClientReference, HomePresentationSetting, TeamMember


@admin.register(HomePresentationSetting)
class HomePresentationSettingAdmin(admin.ModelAdmin):
    fieldsets = (
        ("کنترل سبک صفحه اول", {
            "fields": ("hero_badge", "hero_slider_count", "catalog_heading", "catalog_preview_count", "randomize_hero"),
            "description": "تعداد اسلاید Hero کاملاً قابل تنظیم است؛ برای نمونه ۳، ۱۰ یا ۱۵. بخش معرفی مدل‌ها به‌صورت شبکه ۳×۳ و مقدار پیشنهادی ۹ نمایش داده می‌شود.",
        }),
        ("بخش‌های اعتمادسازی", {
            "fields": ("show_team_section", "show_clients_section"),
            "description": "بخش متخصصان فقط اعضای فعال و بخش مشتریان فقط مجموعه‌های دارای مجوز نمایش را نشان می‌دهد.",
        }),
    )

    def has_add_permission(self, request):
        return not HomePresentationSetting.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "years_experience", "is_featured", "is_active", "sort_order")
    list_filter = ("is_featured", "is_active")
    search_fields = ("name", "role", "short_bio", "expertise", "certifications")
    ordering = ("sort_order", "id")
    fieldsets = (
        ("مشخصات متخصص", {
            "fields": ("name", "role", "photo", "years_experience"),
            "description": "نام، نقش اصلی و تصویر حرفه‌ای عضو مجموعه را وارد کنید.",
        }),
        ("سابقه و توانمندی", {
            "fields": ("short_bio", "expertise", "certifications", "linkedin_url"),
            "description": "هر توانمندی را در یک خط جدا وارد کنید تا در کارت متخصص به‌صورت مرتب نمایش داده شود.",
        }),
        ("نمایش", {
            "fields": ("sort_order", "is_featured", "is_active"),
            "description": "فقط اعضای فعال و ویژه در صفحه اول نمایش داده می‌شوند.",
        }),
    )


@admin.register(ClientReference)
class ClientReferenceAdmin(admin.ModelAdmin):
    list_display = ("name", "industry", "display_permission_confirmed", "is_featured", "is_active", "sort_order")
    list_filter = ("display_permission_confirmed", "is_featured", "is_active", "industry")
    search_fields = ("name", "industry", "project_summary")
    ordering = ("sort_order", "id")
    fieldsets = (
        ("مشخصات مشتری", {
            "fields": ("name", "logo", "industry", "website_url"),
            "description": "فقط اطلاعاتی را وارد کنید که اجازه نمایش عمومی آن را دارید.",
        }),
        ("خلاصه همکاری", {
            "fields": ("project_summary",),
            "description": "نوع خدمت یا نتیجه همکاری را بدون اطلاعات محرمانه بنویسید.",
        }),
        ("مجوز و نمایش", {
            "fields": ("display_permission_confirmed", "sort_order", "is_featured", "is_active"),
            "description": "تا زمانی که مجوز نمایش تأیید نشده باشد، نام و لوگو در سایت عمومی نشان داده نمی‌شود.",
        }),
    )
# END PHASE 14 PRESENTATION ADMIN


# BEGIN PHASE 19 SUPPORT CHAT AND PRIVATE ORDER ATTACHMENT ADMIN
from pathlib import Path as _SupportPath

from django.contrib.admin.utils import unquote as _admin_unquote
from django.db import transaction as _support_transaction
from django.core.exceptions import PermissionDenied as _SupportPermissionDenied
from django.http import JsonResponse as _SupportJsonResponse
from django.shortcuts import get_object_or_404 as _support_get_object_or_404, render as _support_render
from django.urls import path as _support_path, reverse as _support_reverse
from django.utils import timezone as _support_timezone

from .models import OrderAttachment, SupportConversation, SupportMessage
from .support_chat import _validate_attachment as _support_validate_attachment, serialize_message as _serialize_support_message


class OrderAttachmentInline(admin.TabularInline):
    model = OrderAttachment
    extra = 0
    fields = ("file_summary", "note", "created_at")
    readonly_fields = ("file_summary", "created_at")

    @admin.display(description="فایل خصوصی")
    def file_summary(self, obj):
        if not obj or not obj.pk:
            return "پس از ذخیره سفارش، فایل از فرم مشتری قابل مشاهده است."
        download_url = _support_reverse("website:order_attachment_download", args=[obj.public_token])
        preview_url = _support_reverse("website:order_attachment_preview", args=[obj.public_token])
        preview = ""
        if obj.is_image:
            preview = format_html('<a href="{}" target="_blank" rel="noopener noreferrer">{}</a>', preview_url, _order_admin_thumbnail(preview_url, obj.original_name))
        elif obj.is_pdf:
            preview = format_html('<a class="button" href="{}" target="_blank"><i class="ri-file-pdf-2-line"></i> پیش‌نمایش PDF</a>', preview_url)
        return format_html(
            '<div class="admin-private-file">{}<strong>{}</strong><small>{}</small><a class="button" href="{}"><i class="ri-download-2-line"></i> دریافت امن</a></div>',
            preview, obj.original_name, obj.size_label, download_url,
        )


_order_admin_phase19 = admin.site._registry.get(Order)
if _order_admin_phase19 is not None:
    _order_phase19_inlines = list(getattr(_order_admin_phase19, "inlines", ()))
    if OrderAttachmentInline not in _order_phase19_inlines:
        _order_phase19_inlines.append(OrderAttachmentInline)
    _order_admin_phase19.inlines = tuple(_order_phase19_inlines)


@admin.register(OrderAttachment)
class OrderAttachmentAdmin(admin.ModelAdmin):
    list_display = ("original_name", "order", "size_label", "created_at", "secure_download")
    search_fields = ("original_name", "order__phone", "order__first_name", "order__last_name")
    list_filter = ("created_at", "content_type")
    raw_id_fields = ("order",)
    readonly_fields = ("public_token", "size_bytes", "created_at", "secure_download")

    @admin.display(description="دریافت")
    def secure_download(self, obj):
        if not obj or not obj.pk:
            return "-"
        download_url = _support_reverse("website:order_attachment_download", args=[obj.public_token])
        if obj.is_previewable:
            preview_url = _support_reverse("website:order_attachment_preview", args=[obj.public_token])
            return format_html('<a class="button" href="{}" target="_blank">پیش‌نمایش</a> <a class="button" href="{}">دریافت</a>', preview_url, download_url)
        return format_html('<a class="button" href="{}">دریافت فایل خصوصی</a>', download_url)


@admin.register(SupportConversation)
class SupportConversationAdmin(admin.ModelAdmin):
    list_display = ("customer_label", "subject", "status", "assigned_to", "order", "unread_badge", "last_message_at", "open_chat")
    list_filter = ("status", "assigned_to", "created_at", "last_message_at")
    search_fields = ("customer__username", "customer__email", "customer__first_name", "customer__last_name", "subject", "messages__body")
    raw_id_fields = ("customer", "assigned_to", "order")
    readonly_fields = ("public_token", "last_message_at", "created_at", "updated_at", "open_chat")
    ordering = ("-last_message_at", "-updated_at")

    @admin.display(description="مشتری")
    def customer_label(self, obj):
        return obj.customer.get_full_name() or obj.customer.email or obj.customer.get_username()

    @admin.display(description="خوانده‌نشده", ordering="last_message_at")
    def unread_badge(self, obj):
        count = obj.unread_for_staff
        return format_html('<span class="badge bg-{}">{}</span>', "danger" if count else "secondary", count)

    @admin.display(description="گفت‌وگو")
    def open_chat(self, obj):
        if not obj or not obj.pk:
            return "-"
        url = _support_reverse("admin:website_supportconversation_chat", args=[obj.pk])
        return format_html('<a class="button" href="{}"><i class="ri-chat-3-line"></i> باز کردن گفت‌وگو</a>', url)

    def get_urls(self):
        urls = super().get_urls()
        custom = [
            _support_path("unread-count/", self.admin_site.admin_view(self.unread_count_view), name="website_supportconversation_unread_count"),
            _support_path("<path:object_id>/chat/", self.admin_site.admin_view(self.chat_view), name="website_supportconversation_chat"),
            _support_path("<path:object_id>/messages/", self.admin_site.admin_view(self.messages_view), name="website_supportconversation_messages"),
            _support_path("<path:object_id>/send/", self.admin_site.admin_view(self.send_view), name="website_supportconversation_send"),
        ]
        return custom + urls

    def _conversation(self, request, object_id, *, change=False):
        conversation = _support_get_object_or_404(
            SupportConversation.objects.select_related("customer", "assigned_to", "order"),
            pk=_admin_unquote(object_id),
        )
        allowed = self.has_change_permission(request, conversation) if change else self.has_view_permission(request, conversation)
        if not allowed:
            raise _SupportPermissionDenied
        return conversation

    def unread_count_view(self, request):
        if not self.has_view_permission(request):
            raise _SupportPermissionDenied
        unread = SupportMessage.objects.filter(sender__is_staff=False, read_by_staff_at__isnull=True).count()
        return _SupportJsonResponse({"unread": unread})

    def chat_view(self, request, object_id):
        conversation = self._conversation(request, object_id)
        conversation.messages.filter(sender__is_staff=False, read_by_staff_at__isnull=True).update(read_by_staff_at=_support_timezone.now())
        if conversation.assigned_to_id is None and self.has_change_permission(request, conversation):
            conversation.assigned_to = request.user
            conversation.save(update_fields=["assigned_to", "updated_at"])
        context = {
            **self.admin_site.each_context(request),
            "opts": self.model._meta,
            "original": conversation,
            "conversation": conversation,
            "title": f"گفت‌وگو با {conversation.customer.get_full_name() or conversation.customer.get_username()}",
            "messages_url": _support_reverse("admin:website_supportconversation_messages", args=[conversation.pk]),
            "send_url": _support_reverse("admin:website_supportconversation_send", args=[conversation.pk]),
            "change_url": _support_reverse("admin:website_supportconversation_change", args=[conversation.pk]),
        }
        return _support_render(request, "admin/website/supportconversation/chat.html", context)

    def messages_view(self, request, object_id):
        conversation = self._conversation(request, object_id)
        after = request.GET.get("after")
        queryset = conversation.messages.select_related("sender")
        if after and str(after).isdigit():
            queryset = queryset.filter(pk__gt=int(after))
        conversation.messages.filter(sender__is_staff=False, read_by_staff_at__isnull=True).update(read_by_staff_at=_support_timezone.now())
        return _SupportJsonResponse({"messages": [_serialize_support_message(message, request.user) for message in queryset[:250]], "status": conversation.status})

    def send_view(self, request, object_id):
        if request.method != "POST":
            return _SupportJsonResponse({"ok": False, "error": "روش درخواست نامعتبر است."}, status=405)
        conversation = self._conversation(request, object_id, change=True)
        body = (request.POST.get("body") or "").strip()
        attachment = request.FILES.get("attachment")
        if not body and not attachment:
            return _SupportJsonResponse({"ok": False, "error": "متن پیام یا یک پیوست را وارد کنید."}, status=400)
        error = _support_validate_attachment(attachment)
        if error:
            return _SupportJsonResponse({"ok": False, "error": error}, status=400)
        with _support_transaction.atomic():
            message = SupportMessage(conversation=conversation, sender=request.user, body=body)
            if attachment:
                message.attachment = attachment
                message.attachment_name = _SupportPath(attachment.name).name
                message.attachment_content_type = getattr(attachment, "content_type", "") or ""
                message.attachment_size = attachment.size or 0
            message.save()
        return _SupportJsonResponse({"ok": True, "message": _serialize_support_message(message, request.user)})


@admin.register(SupportMessage)
class SupportMessageAdmin(admin.ModelAdmin):
    list_display = ("conversation", "sender", "short_body", "attachment_name", "created_at")
    list_filter = ("sender__is_staff", "created_at")
    search_fields = ("body", "attachment_name", "conversation__customer__username", "conversation__customer__email")
    raw_id_fields = ("conversation", "sender")
    readonly_fields = ("public_token", "created_at", "read_by_customer_at", "read_by_staff_at")

    @admin.display(description="متن")
    def short_body(self, obj):
        return (obj.body[:80] + "…") if len(obj.body) > 80 else obj.body
# END PHASE 19 SUPPORT CHAT AND PRIVATE ORDER ATTACHMENT ADMIN

# BEGIN PHASE 45 MANAGED HOMEPAGE HERO ADMIN
import html as _phase45_html
from django.utils.safestring import mark_safe as _phase45_mark_safe
from .models import HomepageHeroSlide


@admin.register(HomepageHeroSlide)
class HomepageHeroSlideAdmin(admin.ModelAdmin):
    list_display = (
        "slide_preview",
        "effective_title_display",
        "group_display",
        "asset",
        "sort_order",
        "is_active",
        "updated_at",
    )
    list_editable = ("sort_order", "is_active")
    list_filter = ("is_active", "object_fit", "focal_position", "updated_at")
    search_fields = (
        "title_override",
        "group_title",
        "description",
        "asset__title",
        "asset__external_id",
        "asset__source_url",
    )
    autocomplete_fields = ("asset",)
    readonly_fields = ("selected_image_preview", "candidate_image_gallery", "created_at", "updated_at")
    actions = ("activate_selected", "deactivate_selected")
    list_select_related = ("asset", "asset__source")

    fieldsets = (
        ("۱. انتخاب محصول", {
            "fields": ("asset", "candidate_image_gallery"),
            "description": "محصول را جستجو و ذخیره کنید. سپس از گالری پیشنهادی، عکس موردنظر Hero را با یک کلیک انتخاب کنید.",
        }),
        ("۲. تصویر Hero", {
            "fields": ("image_url", "selected_image_preview", "image_alt_text", "object_fit", "focal_position"),
            "description": "Cover برای عکس‌های عریض تمام‌صفحه مناسب است؛ برای محصولاتی که نباید برش بخورند Contain را انتخاب کنید.",
        }),
        ("۳. نوشته روی عکس", {
            "fields": ("group_title", "title_override", "description", "button_text"),
            "description": "این نوشته‌ها فقط اطلاعات همان محصول هستند. معرفی اصلی مجموعه در بخش جداگانه زیر اسلایدر نمایش داده می‌شود.",
        }),
        ("۴. تأیید انتشار", {
            "fields": ("sort_order", "is_active", "created_at", "updated_at"),
            "description": "تا زمانی که «تأیید و نمایش در اسلایدر» فعال نباشد، اسلاید در صفحه اصلی دیده نمی‌شود.",
        }),
    )

    class Media:
        css = {"all": ("css/admin-phase45-hero.css",)}
        js = ("js/admin-phase45-hero.js",)

    @admin.display(description="تصویر")
    def slide_preview(self, obj):
        url = obj.effective_image_url
        if not url:
            return "—"
        return format_html('<img src="{}" class="p45-admin-list-thumb" alt="">', url)

    @admin.display(description="عنوان")
    def effective_title_display(self, obj):
        return obj.effective_title

    @admin.display(description="گروه")
    def group_display(self, obj):
        return obj.effective_group_title

    @admin.display(description="پیش‌نمایش عکس انتخاب‌شده")
    def selected_image_preview(self, obj):
        if not obj:
            return "بعد از انتخاب محصول، پیش‌نمایش در این قسمت نمایش داده می‌شود."
        url = obj.effective_image_url
        if not url:
            return "برای این محصول تصویر قابل نمایش پیدا نشد."
        return format_html(
            '<div class="p45-admin-selected"><img id="p45-selected-preview" src="{}" alt=""><span>تصویری که در Hero استفاده می‌شود</span></div>',
            url,
        )

    @admin.display(description="گالری تصاویر همین محصول")
    def candidate_image_gallery(self, obj):
        if not obj or not obj.pk or not obj.asset_id:
            return "ابتدا محصول را انتخاب و یک‌بار ذخیره کنید؛ سپس تصاویر همان محصول اینجا قابل انتخاب می‌شوند."
        urls = obj.candidate_image_urls()
        if not urls:
            return "تصویر پیشنهادی برای این محصول پیدا نشد؛ می‌توانید URL تصویر را دستی وارد کنید."
        cards = []
        selected = obj.effective_image_url
        for index, url in enumerate(urls, start=1):
            safe_url = _phase45_html.escape(url, quote=True)
            selected_class = " is-selected" if url == selected else ""
            cards.append(
                '<button type="button" class="p45-admin-image-choice{}" data-image-url="{}" title="انتخاب تصویر {}">'
                '<img src="{}" alt="تصویر {}"><span>{}</span></button>'.format(
                    selected_class,
                    safe_url,
                    index,
                    safe_url,
                    index,
                    index,
                )
            )
        return _phase45_mark_safe('<div class="p45-admin-gallery">' + "".join(cards) + "</div>")

    @admin.action(description="تأیید و فعال‌سازی اسلایدهای انتخاب‌شده")
    def activate_selected(self, request, queryset):
        queryset.update(is_active=True)

    @admin.action(description="غیرفعال‌کردن اسلایدهای انتخاب‌شده")
    def deactivate_selected(self, request, queryset):
        queryset.update(is_active=False)


# The legacy presentation setting no longer controls which assets enter Hero.
_phase45_presentation_admin = admin.site._registry.get(HomePresentationSetting)
if _phase45_presentation_admin is not None:
    _phase45_presentation_admin.fieldsets = (
        ("معرفی صفحه اول", {
            "fields": ("hero_badge", "catalog_heading", "catalog_preview_count"),
            "description": "انتخاب تصاویر Hero از بخش «اسلایدهای صفحه اصلی» انجام می‌شود. این قسمت فقط متن معرفی و تعداد مدل‌های بخش‌های پایین صفحه را کنترل می‌کند.",
        }),
        ("بخش‌های اعتماد", {
            "fields": ("show_team_section", "show_clients_section"),
        }),
        ("تنظیمات قدیمی نمایش مدل", {
            "fields": ("hero_slider_count", "randomize_hero"),
            "classes": ("collapse",),
            "description": "این دو گزینه برای سازگاری بخش‌های قدیمی نگه داشته شده‌اند و دیگر انتخاب اسلاید Hero را انجام نمی‌دهند.",
        }),
    )
# END PHASE 45 MANAGED HOMEPAGE HERO ADMIN
