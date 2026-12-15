from __future__ import annotations

from dataclasses import dataclass

from django.conf import settings
from django.contrib import admin
from django.template.response import TemplateResponse
from django.urls import NoReverseMatch, reverse


@dataclass(frozen=True)
class CommandLink:
    label: str
    url: str
    note: str = ""


def _safe_admin_link(request, *, permission: str, url_name: str, label: str, note: str = ""):
    if not request.user.has_perm(permission):
        return None
    try:
        url = reverse(url_name)
    except NoReverseMatch:
        return None
    return CommandLink(label=label, url=url, note=note)


def _section(request, title: str, icon: str, definitions: list[tuple[str, str, str, str]]):
    links = []
    for permission, url_name, label, note in definitions:
        link = _safe_admin_link(
            request,
            permission=permission,
            url_name=url_name,
            label=label,
            note=note,
        )
        if link:
            links.append(link)
    return {"title": title, "icon": icon, "links": links}


def phase50_admin_command_center(request):
    """Business-oriented Admin entry point using only already-registered models.

    Phase50.A deliberately adds no accounting schema. It organizes the mature
    operational models first so finance/sales/purchasing/storefront work is visible
    and permission-aware before Phase50.B introduces double-entry accounting.
    """

    from store.models import (
        AffiliatePayout,
        CostEntry,
        FilamentPurchase,
        StoreOrder,
        StorePayment,
    )
    from store.phase50_commerce_policy import StorePaymentSettings
    from website.models import Payment, SiteSetting
    from website.payment_gateways.registry import gateway_setup_status
    from website.payment_services import payment_gateway_status

    service_pending = Payment.objects.filter(status__in=["pending", "awaiting_review"]).count()
    store_pending = StorePayment.objects.filter(status__in=["pending", "awaiting_review"]).count()
    active_store_orders = StoreOrder.objects.filter(
        status__in=["paid", "processing", "ready", "shipped"]
    ).count()
    draft_purchases = FilamentPurchase.objects.filter(status="draft").count()
    open_payouts = AffiliatePayout.objects.filter(status__in=["requested", "approved"]).count()
    open_cost_entries = CostEntry.objects.count()

    site_setting = SiteSetting.objects.first()
    gateway_ready, gateway_reason = payment_gateway_status(site_setting)
    gateway_setup = gateway_setup_status(site_setting)
    gateway_provider = str(
        getattr(site_setting, "online_payment_provider", "")
        or getattr(settings, "PAYMENT_GATEWAY_PROVIDER", "zarinpal")
        or "zarinpal"
    ).strip()
    gateway_enabled = bool(site_setting and site_setting.online_payment_enabled)
    site_gateway_enabled = bool(
        site_setting and getattr(site_setting, "online_payment_enabled", False)
    )
    merchant_configured = bool(gateway_setup["merchant_configured"])
    gateway_currency = str(gateway_setup["currency"])
    gateway_sandbox = bool(gateway_setup["sandbox"])

    manual_settings = StorePaymentSettings.objects.order_by("pk").first()
    manual_destination_configured = bool(
        manual_settings
        and (
            str(getattr(manual_settings, "card_number", "") or "").strip()
            or str(getattr(manual_settings, "sheba_number", "") or "").strip()
            or str(getattr(manual_settings, "account_number", "") or "").strip()
        )
    )
    manual_holder_configured = bool(
        manual_settings
        and str(getattr(manual_settings, "account_holder", "") or "").strip()
    )
    manual_configured = bool(manual_destination_configured and manual_holder_configured)
    manual_active = bool(
        manual_settings
        and getattr(manual_settings, "is_active", False)
        and manual_configured
    )

    sections = [
        _section(
            request,
            "فروش",
            "ri-shopping-cart-2-line",
            [
                ("website.view_order", "admin:website_order_changelist", "سفارش‌های خدمات", "ثبت سفارش‌های چاپ و ساخت سفارشی"),
                ("website.view_quote", "admin:website_quote_changelist", "پیش‌فاکتورهای خدمات", "قیمت‌گذاری، بیعانه و مانده"),
                ("store.view_storeorder", "admin:store_storeorder_changelist", "سفارش‌های فروشگاه", "فروش محصولات، وضعیت تولید و تحویل"),
                ("store.view_storeinvoice", "admin:store_storeinvoice_changelist", "فاکتورهای فروشگاه", "اسناد فروش صادرشده"),
                ("store.view_returnrequest", "admin:store_returnrequest_changelist", "مرجوعی‌های فروش", "درخواست‌ها و چرخه بازگشت کالا"),
            ],
        ),
        _section(
            request,
            "کاتالوگ، ویترین و Checkout",
            "ri-store-2-line",
            [
                ("store.view_product", "admin:store_product_changelist", "محصولات فروشگاه", "ویرایش محصول، موجودی، قیمت و عملیات افزودن/حذف از اسلایدر"),
                ("store.view_importedprintasset", "admin:store_importedprintasset_changelist", "محصولات واردشده Catalog", "منبع، تصاویر، مجوز و عملیات افزودن/حذف از اسلایدر"),
                ("website.view_homepageheroslide", "admin:website_homepageheroslide_changelist", "اسلایدر صفحه اصلی", "مدیریت حرفه‌ای اسلایدها + ۵ یا ۱۰ محصول رندوم"),
                ("store.view_coupon", "admin:store_coupon_changelist", "کدهای تخفیف", "درصدی/مبلغ ثابت، سقف، تاریخ، محدودیت کاربر و محصول"),
                ("store.view_shippingmethod", "admin:store_shippingmethod_changelist", "روش‌های ارسال", "هزینه پایه فعلی؛ اتصال نرخ زنده شرکت‌های حمل در فاز بعد"),
                ("store.view_pricingsetting", "admin:store_pricingsetting_changelist", "مالیات، بسته‌بندی و قیمت‌گذاری", "VAT، هزینه بسته‌بندی و قواعد پایه فروشگاه"),
                ("store.view_storeaddress", "admin:store_storeaddress_changelist", "آدرس‌های مشتریان", "استان، شهرستان، شهر، کدپستی و آدرس‌های ذخیره‌شده"),
                ("website.view_iranprovince", "admin:website_iranprovince_changelist", "استان‌ها", "داده مرجع تقسیمات کشوری"),
                ("website.view_irancounty", "admin:website_irancounty_changelist", "شهرستان‌ها", "داده مرجع تقسیمات کشوری"),
                ("website.view_irancity", "admin:website_irancity_changelist", "شهرها", "داده مرجع تقسیمات کشوری"),
            ],
        ),
        _section(
            request,
            "خزانه‌داری",
            "ri-bank-card-line",
            [
                ("website.view_payment", "admin:website_payment_changelist", "دریافت‌های خدمات", "کارت‌به‌کارت، بیعانه، تسویه و درگاه"),
                ("store.view_storepayment", "admin:store_storepayment_changelist", "پرداخت‌های فروشگاه", "پرداخت‌های متصل به سفارش فروشگاهی"),
                ("store.view_storepaymentsettings", "admin:store_storepaymentsettings_changelist", "تنظیمات کارت‌به‌کارت", "مقصد واریز دستی، وضعیت فعال‌بودن و راهنمای مشتری"),
                ("store.view_affiliatepayout", "admin:store_affiliatepayout_changelist", "تسویه همکاران فروش", "پرداخت پورسانت و شماره پیگیری"),
                ("website.change_sitesetting", "admin:website_sitesetting_changelist", "تنظیمات پرداخت", "کارت دریافت وجه و درگاه آنلاین"),
            ],
        ),
        _section(
            request,
            "حسابداری و دفاتر موجود",
            "ri-book-2-line",
            [
                ("website.view_paymentledgerentry", "admin:website_paymentledgerentry_changelist", "دفتر رخدادهای پرداخت خدمات", "دفتر immutable پرداخت‌های خدمات"),
                ("store.view_affiliateledgerentry", "admin:store_affiliateledgerentry_changelist", "دفتر مالی همکاران", "کمیسیون و تسویه همکاران فروش"),
                ("store.view_businessfinancedashboard", "admin:store_businessfinancedashboard_changelist", "داشبورد مالی و سود", "درآمد، هزینه، تولید و موجودی فعلی"),
                ("store.view_costentry", "admin:store_costentry_changelist", "هزینه‌ها و درآمدهای جانبی", "هزینه‌های پروژه و هزینه‌های عمومی"),
            ],
        ),
        _section(
            request,
            "خرید و تأمین",
            "ri-truck-line",
            [
                ("store.view_filamentpurchase", "admin:store_filamentpurchase_changelist", "خریدهای فیلامنت", "فاکتور خرید و ورود رول به انبار"),
                ("store.view_filamentspool", "admin:store_filamentspool_changelist", "رول‌های فیلامنت", "موجودی واقعی و بهای تمام‌شده"),
                ("store.view_filamentmovement", "admin:store_filamentmovement_changelist", "گردش خرید و مصرف فیلامنت", "ورود، مصرف، پرت، اصلاح و برگشت"),
            ],
        ),
        _section(
            request,
            "انبار و تولید",
            "ri-printer-line",
            [
                ("store.view_productionjob", "admin:store_productionjob_changelist", "پروژه‌های تولید", "اتصال فروش به تولید و سود پروژه"),
                ("store.view_inventorymovement", "admin:store_inventorymovement_changelist", "گردش موجودی فروشگاه", "رزرو، خروج و اصلاح موجودی"),
                ("store.view_productvariant", "admin:store_productvariant_changelist", "تنوع و موجودی محصولات", "موجودی قابل فروش و هشدار کمبود"),
                ("website.view_material", "admin:website_material_changelist", "متریال‌ها", "قیمت خرید/فروش و موجودی وزنی"),
            ],
        ),
    ]

    context = {
        **admin.site.each_context(request),
        "title": "مرکز مالی، فروش و عملیات 3DPrintHub",
        "phase50_sections": [section for section in sections if section["links"]],
        "phase50_payment_readiness": {
            "gateway_ready": bool(gateway_ready),
            "gateway_reason": str(gateway_reason or ""),
            "gateway_enabled": gateway_enabled,
            "site_gateway_enabled": site_gateway_enabled,
            "provider": gateway_provider,
            "merchant_configured": merchant_configured,
            "merchant_mask": gateway_setup["merchant_mask"],
            "currency": gateway_currency,
            "sandbox": gateway_sandbox,
            "manual_exists": manual_settings is not None,
            "manual_configured": manual_configured,
            "manual_active": manual_active,
        },
        "phase50_metrics": [
            ("پرداخت خدمات در انتظار", service_pending),
            ("پرداخت فروشگاه در انتظار", store_pending),
            ("سفارش فروشگاهی فعال", active_store_orders),
            ("خرید فیلامنت پیش‌نویس", draft_purchases),
            ("تسویه همکار باز", open_payouts),
            ("ردیف هزینه ثبت‌شده", open_cost_entries),
        ],
        "phase50_future": [
            "نرخ زنده ارسال: Adapter رسمی پست / تیپاکس / ماهکس + وزن بسته‌بندی و ابعاد",
            "سخت‌سازی پرداخت فروشگاه و یکپارچه‌سازی StorePayment با Verify سروربه‌سرور درگاه",
            "کدینگ حساب‌ها: کل / معین / تفصیلی",
            "اسناد حسابداری دوطرفه و دفتر روزنامه",
            "حساب بانکی، صندوق، دریافت و پرداخت عمومی",
            "تأمین‌کننده و فاکتور خرید عمومی",
            "دفتر مشتری/تأمین‌کننده و تراز آزمایشی",
            "تطبیق بانکی، استرداد کنترل‌شده و گزارش‌های مالی",
        ],
    }
    return TemplateResponse(request, "admin/phase50_command_center.html", context)


def install_admin_completeness() -> None:
    """Add safe browsing ergonomics to mature ModelAdmins without schema changes."""

    from store.models import AffiliatePayout, CostEntry, FilamentPurchase, ProductionJob, StoreOrder, StorePayment
    from website.models import Payment, PaymentLedgerEntry

    contracts = {
        Payment: "created_at",
        PaymentLedgerEntry: "created_at",
        StorePayment: "created_at",
        StoreOrder: "created_at",
        FilamentPurchase: "purchased_at",
        CostEntry: "incurred_at",
        ProductionJob: "created_at",
        AffiliatePayout: "requested_at",
    }

    for model, date_field in contracts.items():
        model_admin = admin.site._registry.get(model)
        if model_admin is None:
            continue
        # Django's date_hierarchy asks MySQL to convert timestamps with
        # CONVERT_TZ(). Shared-host MySQL installations may lack timezone
        # tables, which makes the conversion return NULL and the changelist
        # fail while rendering. The built-in DateFieldListFilter keeps useful
        # date navigation through range bounds without database timezone
        # conversion.
        model_admin.date_hierarchy = None
        existing_filters = list(model_admin.list_filter or ())
        if date_field not in existing_filters:
            existing_filters.append(date_field)
        model_admin.list_filter = tuple(existing_filters)
        model_admin.list_per_page = 50
