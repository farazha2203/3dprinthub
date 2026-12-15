"""Reusable payment-provider contracts and adapters."""

from .base import (
    BasePaymentGateway,
    GatewayRequestResult,
    GatewayVerifyResult,
    PaymentGatewayError,
    PaymentGatewayTemporaryError,
)

__all__ = [
    "BasePaymentGateway", "GatewayRequestResult", "GatewayVerifyResult",
    "PaymentGatewayError", "PaymentGatewayTemporaryError",
]
