from __future__ import annotations

from django.conf import settings

from .base import BasePaymentGateway, PaymentGatewayError
from .zarinpal import ZarinPalGateway


def gateway_configuration_status(site_setting=None) -> tuple[bool, str]:
    if not bool(getattr(settings, "PAYMENT_GATEWAY_ENABLED", False)):
        return False, "پرداخت آنلاین در تنظیمات محیط غیرفعال است."
    if site_setting is not None and not bool(getattr(site_setting, "online_payment_enabled", False)):
        return False, "پرداخت آنلاین در تنظیمات سایت غیرفعال است."
    provider = str(
        getattr(site_setting, "online_payment_provider", "")
        or getattr(settings, "PAYMENT_GATEWAY_PROVIDER", "zarinpal")
    ).strip().lower()
    if provider != "zarinpal":
        return False, "ارائه‌دهنده پرداخت آنلاین پشتیبانی نمی‌شود."
    if not str(getattr(settings, "ZARINPAL_MERCHANT_ID", "") or "").strip():
        return False, "شناسه پذیرنده زرین‌پال در .env ثبت نشده است."
    return True, "آماده"


def gateway_setup_status(site_setting=None) -> dict[str, object]:
    """Return secret-free, actionable readiness facts for the operator UI."""
    provider = str(
        getattr(site_setting, "online_payment_provider", "")
        or getattr(settings, "PAYMENT_GATEWAY_PROVIDER", "zarinpal")
    ).strip().lower()
    enabled_env = bool(getattr(settings, "PAYMENT_GATEWAY_ENABLED", False))
    enabled_site = bool(site_setting and getattr(site_setting, "online_payment_enabled", False))
    merchant_configured = bool(str(getattr(settings, "ZARINPAL_MERCHANT_ID", "") or "").strip())
    sandbox = bool(getattr(settings, "ZARINPAL_SANDBOX", False))
    ready, reason = gateway_configuration_status(site_setting)
    checks = [
        {"label": "درگاه در محیط سرور", "ok": enabled_env, "detail": "فعال" if enabled_env else "غیرفعال؛ PAYMENT_GATEWAY_ENABLED=1"},
        {"label": "شناسه پذیرنده", "ok": merchant_configured, "detail": "ثبت‌شده" if merchant_configured else "ثبت‌نشده؛ ZARINPAL_MERCHANT_ID"},
        {"label": "درگاه در تنظیمات سایت", "ok": enabled_site, "detail": "فعال" if enabled_site else "غیرفعال"},
        {"label": "ارائه‌دهنده", "ok": provider == "zarinpal", "detail": "زرین‌پال" if provider == "zarinpal" else "پشتیبانی‌نشده"},
    ]
    return {
        "ready": ready,
        "reason": reason,
        "provider": provider,
        "sandbox": sandbox,
        "currency": str(getattr(settings, "ZARINPAL_CURRENCY", "IRT") or "IRT").upper(),
        "checks": checks,
        "service_checkout": True,
        "store_checkout": True,
        "manual_payment_preserved": True,
        "next_steps": [
            "Merchant ID را فقط در Environment/Secret Manager هاست ثبت کنید؛ در پنل، دیتابیس، چت یا کد وارد نکنید.",
            "برای پذیرش Sandbox، ZARINPAL_SANDBOX=1 و PAYMENT_GATEWAY_ENABLED=1 را روی محیط آزمایشی بگذارید.",
            "بعد از تکمیل پرداخت، Callback، Verify، رسید، دفتر مالی و تحویل را روی سفارش آزمایشی بررسی کنید.",
            "برای دریافت واقعی، ابتدا Sandbox را خاموش و Merchant ID پذیرنده را روی Host ثبت کنید؛ سپس در تنظیمات سایت پرداخت را روشن کنید.",
        ],
    }


def get_payment_gateway(site_setting=None, *, require_enabled: bool = True, provider_slug: str = "") -> BasePaymentGateway:
    if require_enabled:
        ready, reason = gateway_configuration_status(site_setting)
        if not ready:
            raise PaymentGatewayError(reason)
    elif not str(getattr(settings, "ZARINPAL_MERCHANT_ID", "") or "").strip():
        raise PaymentGatewayError("شناسه پذیرنده زرین‌پال برای Verify تنظیم نشده است.")
    provider = str(
        provider_slug
        or getattr(site_setting, "online_payment_provider", "")
        or getattr(settings, "PAYMENT_GATEWAY_PROVIDER", "zarinpal")
    ).strip().lower()
    if provider == "zarinpal":
        return ZarinPalGateway()
    raise PaymentGatewayError("درگاه پرداخت انتخاب‌شده پشتیبانی نمی‌شود.")
