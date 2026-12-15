from __future__ import annotations

from django.conf import settings
from django.core.exceptions import ImproperlyConfigured

from .base import BasePaymentGateway, PaymentGatewayError
from .zarinpal import ZarinPalConfig, ZarinPalGateway


def _effective_config(site_setting=None) -> tuple[str, bool, str, bool, str]:
    """Resolve Admin-managed settings first; keep environment values as a legacy fallback."""
    if site_setting is not None and getattr(site_setting, "online_payment_merchant_encrypted", ""):
        try:
            merchant_id = site_setting.get_online_payment_merchant_id()
        except ImproperlyConfigured:
            return "", bool(site_setting.online_payment_sandbox), str(site_setting.online_payment_currency or "IRT"), bool(site_setting.online_payment_enabled), "credential_unreadable"
        return (
            merchant_id,
            bool(site_setting.online_payment_sandbox),
            str(site_setting.online_payment_currency or "IRT").upper(),
            bool(site_setting.online_payment_enabled),
            "admin",
        )
    return (
        str(getattr(settings, "ZARINPAL_MERCHANT_ID", "") or "").strip(),
        bool(getattr(settings, "ZARINPAL_SANDBOX", False)),
        str(getattr(settings, "ZARINPAL_CURRENCY", "IRT") or "IRT").upper(),
        bool(getattr(settings, "PAYMENT_GATEWAY_ENABLED", False)),
        "environment",
    )


def gateway_configuration_status(site_setting=None) -> tuple[bool, str]:
    if site_setting is not None and not bool(getattr(site_setting, "online_payment_enabled", False)):
        return False, "پرداخت آنلاین در تنظیمات سایت غیرفعال است."
    provider = str(
        getattr(site_setting, "online_payment_provider", "")
        or getattr(settings, "PAYMENT_GATEWAY_PROVIDER", "zarinpal")
    ).strip().lower()
    if provider != "zarinpal":
        return False, "ارائه‌دهنده پرداخت آنلاین پشتیبانی نمی‌شود."
    merchant_id, _sandbox, currency, env_enabled, source = _effective_config(site_setting)
    if source == "credential_unreadable":
        return False, "شناسه ذخیره‌شده قابل بازگشایی نیست؛ تا بازیابی کلید رمزنگاری درگاه غیرفعال می‌ماند."
    if not merchant_id:
        if source == "environment":
            return False, "شناسه پذیرنده در تنظیمات اختصاصی درگاه وارد نشده است."
        return False, "شناسه پذیرنده زرین‌پال ثبت نشده است."
    if source == "environment" and not env_enabled:
        return False, "درگاه از محیط سرور غیرفعال است و هنوز تنظیمات پنل برای آن ثبت نشده است."
    if currency not in {"IRT", "IRR"}:
        return False, "واحد پول درگاه باید IRT یا IRR باشد."
    return True, "آماده"


def gateway_setup_status(site_setting=None) -> dict[str, object]:
    """Return secret-free, actionable readiness facts for the operator UI."""
    provider = str(
        getattr(site_setting, "online_payment_provider", "")
        or getattr(settings, "PAYMENT_GATEWAY_PROVIDER", "zarinpal")
    ).strip().lower()
    merchant_id, sandbox, currency, enabled_env, source = _effective_config(site_setting)
    enabled_site = bool(site_setting and getattr(site_setting, "online_payment_enabled", False))
    merchant_configured = bool(merchant_id)
    ready, reason = gateway_configuration_status(site_setting)
    checks = [
        {"label": "شناسه پذیرنده", "ok": merchant_configured, "detail": "ثبت‌شده و رمز‌شده در پنل" if merchant_configured and source == "admin" else ("ثبت‌شده در تنظیمات سرور" if merchant_configured else "ثبت‌نشده" )},
        {"label": "درگاه در تنظیمات سایت", "ok": enabled_site, "detail": "فعال" if enabled_site else "غیرفعال"},
        {"label": "ارائه‌دهنده", "ok": provider == "zarinpal", "detail": "زرین‌پال" if provider == "zarinpal" else "پشتیبانی‌نشده"},
    ]
    if source == "environment":
        checks.append({"label": "درگاه قدیمی سرور", "ok": enabled_env, "detail": "فعال" if enabled_env else "غیرفعال؛ تنظیمات جدید پنل را تکمیل کنید"})
    try:
        from website.payment_secret_storage import mask_gateway_secret
        merchant_mask = mask_gateway_secret(merchant_id)
    except ImproperlyConfigured:
        merchant_mask = "ثبت شده؛ خطا در خواندن رمز"
    return {
        "ready": ready,
        "reason": reason,
        "provider": provider,
        "sandbox": sandbox,
        "currency": currency,
        "merchant_configured": merchant_configured,
        "merchant_mask": merchant_mask,
        "source": source,
        "checks": checks,
        "service_checkout": True,
        "store_checkout": True,
        "manual_payment_preserved": True,
        "next_steps": [
            "نام، توضیح، Merchant ID، واحد و حالت تست را از صفحه تنظیمات اختصاصی همین پنل مدیریت کنید؛ Merchant ID رمز‌شده ذخیره می‌شود و نمایش داده نمی‌شود.",
            "حالت Sandbox به‌صورت پیش‌فرض فعال است؛ ابتدا با پذیرنده آزمایشی و سفارش جداگانه تست کنید.",
            "بعد از تکمیل پرداخت، Callback، Verify، رسید، دفتر مالی و تحویل را روی سفارش آزمایشی بررسی کنید.",
            "فعال‌سازی دریافت وجه واقعی در این صفحه انجام نمی‌شود و به فرایند مجزای تأیید و آزمون نیاز دارد.",
            "نرخ کارمزد فقط برای ثبت/گزارش است و در حال حاضر به مبلغ مشتری اضافه یا از دفتر مالی کسر نمی‌شود.",
        ],
    }


def get_payment_gateway(site_setting=None, *, require_enabled: bool = True, provider_slug: str = "", encrypted_snapshot: str | None = None) -> BasePaymentGateway:
    if encrypted_snapshot:
        return get_payment_gateway_for_attempt(encrypted_snapshot)
    if require_enabled:
        ready, reason = gateway_configuration_status(site_setting)
        if not ready:
            raise PaymentGatewayError(reason)
    merchant_id, sandbox, currency, _env_enabled, source = _effective_config(site_setting)
    if not merchant_id:
        raise PaymentGatewayError("شناسه پذیرنده زرین‌پال برای پرداخت/تطبیق ثبت نشده است.")
    provider = str(
        provider_slug
        or getattr(site_setting, "online_payment_provider", "")
        or getattr(settings, "PAYMENT_GATEWAY_PROVIDER", "zarinpal")
    ).strip().lower()
    if provider == "zarinpal":
        return ZarinPalGateway(ZarinPalConfig(
            merchant_id=merchant_id,
            sandbox=sandbox,
            currency=currency,
            timeout=int(getattr(settings, "PAYMENT_GATEWAY_HTTP_TIMEOUT", 15) or 15),
        ))
    raise PaymentGatewayError("درگاه پرداخت انتخاب‌شده پشتیبانی نمی‌شود.")


def get_payment_gateway_for_attempt(encrypted_snapshot: str) -> BasePaymentGateway:
    """Build Verify client from the encrypted config captured at Request time."""
    from website.payment_secret_storage import decrypt_payment_config

    try:
        config = decrypt_payment_config(encrypted_snapshot)
        return ZarinPalGateway(ZarinPalConfig(
            merchant_id=str(config["merchant_id"]),
            sandbox=bool(config["sandbox"]),
            currency=str(config["currency"]),
            timeout=int(getattr(settings, "PAYMENT_GATEWAY_HTTP_TIMEOUT", 15) or 15),
        ))
    except (ImproperlyConfigured, KeyError, TypeError, ValueError) as exc:
        raise PaymentGatewayError("تنظیمات رمز‌شدهٔ همین تلاش پرداخت در دسترس نیست؛ نیازمند تطبیق اپراتور است.") from exc
