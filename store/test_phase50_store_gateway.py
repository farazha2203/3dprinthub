from types import SimpleNamespace
from unittest.mock import patch

from django.test import TestCase, override_settings
from django.urls import reverse

from website.models import SiteSetting
from website.payment_gateways.base import GatewayRequestResult, GatewayVerifyResult, PaymentGatewayTemporaryError

from .models import StorePayment
from .tests import StoreCheckoutTests


@override_settings(
    PAYMENT_GATEWAY_ENABLED=True,
    ZARINPAL_MERCHANT_ID="00000000-0000-0000-0000-000000000000",
    ZARINPAL_SANDBOX=True,
    ZARINPAL_CURRENCY="IRT",
)
class StoreZarinPalCheckoutTests(TestCase):
    def setUp(self):
        StoreCheckoutTests.setUp(self)
        SiteSetting.objects.create(online_payment_enabled=True, online_payment_provider="zarinpal")

    def _checkout(self, quantity=2):
        return StoreCheckoutTests._checkout(self, quantity=quantity)

    def test_gateway_checkout_creates_order_then_verified_callback_finalizes_once(self):
        request_result = GatewayRequestResult(
            authority="A000000000000000000000000000000001",
            checkout_url="https://sandbox.zarinpal.com/pg/StartPay/A000000000000000000000000000000001",
            status_code=100,
            raw_response={"data": {"code": 100}},
        )
        gateway = SimpleNamespace(
            start_url="https://sandbox.zarinpal.com/pg/StartPay/",
            currency="IRT",
            amount_for_provider=lambda amount: amount,
            create_payment=lambda **kwargs: request_result,
            verify_payment=lambda **kwargs: GatewayVerifyResult(
                success=True, status_code=100, ref_id="90001", raw_response={"data": {"code": 100, "ref_id": "90001"}}
            ),
        )
        with patch("store.phase50_store_gateway.get_payment_gateway", return_value=gateway):
            order = self._checkout_gateway()
            response = self.client.get(reverse("store:gateway_start", args=[order.order_number]))
            self.assertEqual(response.status_code, 302)
            payment = order.payments.get(method="gateway")
            callback = reverse("store:gateway_callback", args=[payment.callback_token])
            response = self.client.get(callback, {"Status": "OK", "Authority": payment.authority})
            self.assertRedirects(response, reverse("store:order_success", args=[order.order_number]), fetch_redirect_response=False)
            response = self.client.get(callback, {"Status": "OK", "Authority": payment.authority})
            self.assertEqual(response.status_code, 302)

        payment.refresh_from_db()
        order.refresh_from_db()
        self.assertEqual(payment.status, "paid")
        self.assertEqual(payment.ref_id, "90001")
        self.assertEqual(order.payment_status, "paid")
        self.assertTrue(hasattr(order, "invoice"))
        self.assertEqual(order.events.filter(title="پرداخت سفارش تأیید شد").count(), 1)

    def test_gateway_callback_requires_exact_authority_and_verified_status(self):
        order = self._checkout(quantity=1)
        payment = StorePayment.objects.create(order=order, amount=order.total_amount, method="gateway", authority="EXPECTED")
        response = self.client.get(reverse("store:gateway_callback", args=[payment.callback_token]), {"Status": "OK", "Authority": "OTHER"})
        self.assertEqual(response.status_code, 302)
        payment.refresh_from_db()
        order.refresh_from_db()
        self.assertEqual(payment.status, "cancelled")
        self.assertEqual(order.payment_status, "pending")

    @override_settings(PAYMENT_GATEWAY_ENABLED=False)
    def test_gateway_option_stays_hidden_until_environment_is_enabled(self):
        from .forms import CheckoutOperationsForm

        form = CheckoutOperationsForm(user=self.user, subtotal=100_000)
        self.assertEqual([value for value, _label in form.fields["payment_method"].choices], ["bank_transfer"])

    def test_ambiguous_request_is_not_retried_automatically(self):
        from unittest.mock import Mock

        order = self._checkout_gateway()
        gateway = SimpleNamespace(
            create_payment=Mock(side_effect=PaymentGatewayTemporaryError("connection timed out")),
        )
        with patch("store.phase50_store_gateway.get_payment_gateway", return_value=gateway):
            first = self.client.get(reverse("store:gateway_start", args=[order.order_number]))
            second = self.client.get(reverse("store:gateway_start", args=[order.order_number]))
        self.assertEqual(first.status_code, 302)
        self.assertEqual(second.status_code, 302)
        self.assertEqual(gateway.create_payment.call_count, 1)
        payment = order.payments.get(method="gateway")
        self.assertEqual(payment.raw_response["request_state"], "unknown")
        self.assertEqual(payment.status, "pending")

    def test_gateway_redirect_must_use_official_zarinpal_host(self):
        order = self._checkout_gateway()
        gateway = SimpleNamespace(
            currency="IRT",
            amount_for_provider=lambda amount: amount,
            create_payment=lambda **kwargs: GatewayRequestResult(
                authority="A000000000000000000000000000000002",
                checkout_url="https://attacker.example/pay",
                status_code=100,
            ),
        )
        with patch("store.phase50_store_gateway.get_payment_gateway", return_value=gateway):
            response = self.client.get(reverse("store:gateway_start", args=[order.order_number]))
        self.assertRedirects(response, reverse("store:order_detail", args=[order.order_number]), fetch_redirect_response=False)
        payment = order.payments.get(method="gateway")
        self.assertEqual(payment.raw_response["request_state"], "unknown")
        self.assertEqual(payment.authority, "A000000000000000000000000000000002")

    def _checkout_gateway(self):
        response = self.client.post(
            reverse("store:cart_add", args=[self.product.slug]),
            {"variant_id": self.variant.pk, "quantity": 1},
        )
        self.assertEqual(response.status_code, 302)
        response = self.client.post(reverse("store:checkout"), {
            "shipping_method": self.shipping.pk,
            "full_name": "خریدار تست",
            "phone": "09120000000",
            "email": "buyer@example.com",
            "province": "اصفهان",
            "city": "اصفهان",
            "address": "خیابان تست",
            "postal_code": "1234567890",
            "payment_method": "gateway",
            "save_address": "on",
        })
        self.assertEqual(response.status_code, 302)
        return self.user.store_orders.latest("created_at")


class StorePaymentAdminRouteTests(TestCase):
    def setUp(self):
        from django.contrib.auth import get_user_model

        self.admin = get_user_model().objects.create_superuser("payment-admin", "admin@example.test", "test-password")
        self.client.force_login(self.admin)

    def test_payment_admin_changelists_render(self):
        for route in (
            "admin:store_storepayment_changelist",
            "admin:website_payment_changelist",
            "admin:website_paymentledgerentry_changelist",
            "admin:website_sitesetting_changelist",
        ):
            with self.subTest(route=route):
                response = self.client.get(reverse(route))
                self.assertEqual(response.status_code, 200)

    def test_site_settings_change_form_displays_safe_gateway_readiness(self):
        setting = SiteSetting.objects.create(online_payment_enabled=False)
        response = self.client.get(reverse("admin:website_sitesetting_change", args=[setting.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "وضعیت آمادگی درگاه")
        self.assertNotContains(response, "ZARINPAL_MERCHANT_ID")
