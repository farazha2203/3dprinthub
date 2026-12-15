"""Authenticated encryption for gateway credentials stored by the Admin UI.

The Django SECRET_KEY is the key-encryption root; keep it stable and backed up
outside the database. Rotating it requires re-encrypting gateway credentials
before the rotation. Ciphertext is versioned so future key rotation can be
introduced explicitly.
"""

from __future__ import annotations

import base64
import hashlib
import os
import json

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from django.conf import settings
from django.core.exceptions import ImproperlyConfigured


_PREFIX = "v1:"
_AAD = b"3dprinthub:zarinpal:merchant-id:v1"


def _key() -> bytes:
    secret_key = str(getattr(settings, "SECRET_KEY", "") or "")
    if not secret_key or "unsafe-development" in secret_key:
        raise ImproperlyConfigured("A strong stable Django SECRET_KEY is required to store gateway credentials.")
    return hashlib.sha256(b"3dprinthub-payment-secret-v1:" + secret_key.encode("utf-8")).digest()


def encrypt_gateway_secret(value: str) -> str:
    value = str(value or "").strip()
    if not value:
        return ""
    nonce = os.urandom(12)
    ciphertext = AESGCM(_key()).encrypt(nonce, value.encode("utf-8"), _AAD)
    token = base64.urlsafe_b64encode(nonce + ciphertext).decode("ascii")
    return _PREFIX + token


def decrypt_gateway_secret(token: str) -> str:
    token = str(token or "")
    if not token.startswith(_PREFIX):
        raise ImproperlyConfigured("Stored gateway credential uses an unsupported encryption version.")
    try:
        payload = base64.urlsafe_b64decode(token[len(_PREFIX):].encode("ascii"))
        plaintext = AESGCM(_key()).decrypt(payload[:12], payload[12:], _AAD).decode("utf-8")
    except (ValueError, UnicodeError, InvalidTag) as exc:
        raise ImproperlyConfigured("Stored gateway credential cannot be decrypted; disable online payments and restore its key.") from exc
    return plaintext


def encrypt_payment_config(merchant_id: str, *, sandbox: bool, currency: str) -> str:
    """Seal immutable provider credentials/config for one payment attempt."""
    payload = json.dumps({"merchant_id": str(merchant_id), "sandbox": bool(sandbox), "currency": str(currency).upper()}, separators=(",", ":"))
    nonce = os.urandom(12)
    aad = b"3dprinthub:zarinpal:payment-attempt:v1"
    ciphertext = AESGCM(_key()).encrypt(nonce, payload.encode("utf-8"), aad)
    return "v1:" + base64.urlsafe_b64encode(nonce + ciphertext).decode("ascii")


def decrypt_payment_config(token: str) -> dict[str, object]:
    token = str(token or "")
    if not token.startswith(_PREFIX):
        raise ImproperlyConfigured("Payment attempt configuration is missing or unsupported.")
    try:
        payload = base64.urlsafe_b64decode(token[len(_PREFIX):].encode("ascii"))
        aad = b"3dprinthub:zarinpal:payment-attempt:v1"
        value = json.loads(AESGCM(_key()).decrypt(payload[:12], payload[12:], aad).decode("utf-8"))
        if not isinstance(value, dict) or not value.get("merchant_id") or value.get("currency") not in {"IRT", "IRR"}:
            raise ValueError("invalid config")
        return value
    except (ValueError, UnicodeError, InvalidTag) as exc:
        raise ImproperlyConfigured("Payment attempt configuration cannot be decrypted.") from exc


def encrypt_current_payment_config(site_setting=None, gateway=None) -> str:
    from website.payment_gateways.registry import _effective_config

    if gateway is not None and getattr(gateway, "merchant_id", None):
        merchant_id = gateway.merchant_id
        sandbox = gateway.sandbox
        currency = gateway.currency
    else:
        merchant_id, sandbox, currency, _enabled, _source = _effective_config(site_setting)
    if not merchant_id:
        raise ImproperlyConfigured("No merchant credential is available for this payment attempt.")
    return encrypt_payment_config(merchant_id, sandbox=sandbox, currency=currency)


def mask_gateway_secret(value: str) -> str:
    value = str(value or "")
    if not value:
        return "ثبت نشده"
    if len(value) <= 8:
        return "••••••••"
    return f"{value[:4]}…{value[-4:]}"
