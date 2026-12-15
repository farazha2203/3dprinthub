"""Backward-compatible import for the reusable shared ZarinPal adapter."""

# Keep this module and requests alias so existing imports and tests remain valid.
import requests

from shared.payment_gateways.zarinpal import ZarinPalConfig, ZarinPalGateway

__all__ = ["ZarinPalConfig", "ZarinPalGateway"]
