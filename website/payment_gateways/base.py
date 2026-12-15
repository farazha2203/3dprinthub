"""Backward-compatible aliases for the shared payment provider contract."""

from shared.payment_gateways.base import (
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
