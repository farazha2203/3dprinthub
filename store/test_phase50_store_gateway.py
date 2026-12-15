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

    def test_gateway_start_enforces_admin_minimum_and_maximum_amounts(self):
        order = self._checkout_gateway()
        setting = SiteSetting.objects.get()
        setting.online_payment_minimum_toman = order.total_amount + 1
        setting.save(update_fields=["online_payment_minimum_toman"])
        with patch("store.phase50_store_gateway.get_payment_gateway") as get_gateway:
            response = self.client.get(reverse("store:gateway_start", args=[order.order_number]))
        self.assertRedirects(response, reverse("store:order_detail", args=[order.order_number]), fetch_redirect_response=False)
        get_gateway.assert_not_called()
        self.assertEqual(order.payments.filter(method="gateway", authority="").count(), 1)

        setting.online_payment_minimum_toman = 0
        setting.online_payment_maximum_toman = order.total_amount - 1
        setting.save(update_fields=["online_payment_minimum_toman", "online_payment_maximum_toman"])
        with patch("store.phase50_store_gateway.get_payment_gateway") as get_gateway:
            response = self.client.get(reverse("store:gateway_start", args=[order.order_number]))
        self.assertRedirects(response, reverse("store:order_detail", args=[order.order_number]), fetch_redirect_response=False)
        get_gateway.assert_not_called()
        self.assertEqual(order.payments.filter(method="gateway", authority="").count(), 1)

    def test_gateway_callback_requires_exact_authority_and_verified_status(self):
        order = self._checkout(quantity=1)
        payment = StorePayment.objects.create(order=order, amount=order.total_amount, method="gateway", authority="EXPECTED")
        response = self.client.get(reverse("store:gateway_callback", args=[payment.callback_token]), {"Status": "OK", "Authority": "OTHER"})
        self.assertEqual(response.status_code, 302, f"path={response.wsgi_request.path} body={response.content[:200]!r}")
        payment.refresh_from_db()
        order.refresh_from_db()
        self.assertEqual(payment.status, "pending")
        self.assertEqual(order.payment_status, "pending")

    def test_gateway_callback_without_completion_status_keeps_attempt_verifiable(self):
        order = self._checkout(quantity=1)
        payment = StorePayment.objects.create(
            order=order, amount=order.total_amount, method="gateway", authority="INCOMPLETE-CALLBACK",
            raw_response={"request_state": "ready", "gateway_amount": order.total_amount, "currency": "IRT"},
        )
        with patch("store.phase50_store_gateway.get_payment_gateway") as get_gateway:
            response = self.client.get(reverse("store:gateway_callback", args=[payment.callback_token]), {
                "Status": "NOK", "Authority": payment.authority,
            })
        self.assertEqual(response.status_code, 302)
        get_gateway.assert_not_called()
        payment.refresh_from_db()
        self.assertEqual(payment.status, "pending")
        self.assertEqual(payment.raw_response["callback_state"], "not_completed")

    def test_verified_callback_for_cancelled_order_requires_financial_reconciliation(self):
        order = self._checkout(quantity=1)
        order.status = "cancelled"
        order.save(update_fields=["status", "updated_at"])
        payment = StorePayment.objects.create(
            order=order, amount=order.total_amount, method="gateway", authority="LATE-PAID",
            raw_response={"request_state": "ready", "gateway_amount": order.total_amount, "currency": "IRT"},
        )
        gateway = SimpleNamespace(verify_payment=lambda **kwargs: GatewayVerifyResult(
            success=True, status_code=100, ref_id="LATE-REF", raw_response={"data": {"code": 100, "ref_id": "LATE-REF"}},
        ))
        with patch("store.phase50_store_gateway.get_payment_gateway", return_value=gateway):
            response = self.client.get(reverse("store:gateway_callback", args=[payment.callback_token]), {
                "Status": "OK", "Authority": payment.authority,
            })
        self.assertRedirects(response, reverse("store:order_detail", args=[order.order_number]), fetch_redirect_response=False)
        payment.refresh_from_db()
        order.refresh_from_db()
        self.assertEqual(payment.status, "pending")
        self.assertEqual(payment.ref_id, "LATE-REF")
        self.assertEqual(payment.raw_response["verify_state"], "verified_order_terminal")
        self.assertEqual(order.status, "cancelled")
        self.assertEqual(order.payment_status, "pending")
        self.assertFalse(hasattr(order, "invoice"))

    def test_callback_success_does_not_override_payment_cancelled_during_verify(self):
        order = self._checkout(quantity=1)
        payment = StorePayment.objects.create(
            order=order, amount=order.total_amount, method="gateway", authority="RACING-ATTEMPT",
            raw_response={"request_state": "ready", "gateway_amount": order.total_amount, "currency": "IRT"},
        )

        def cancel_during_verify(**kwargs):
            StorePayment.objects.filter(pk=payment.pk).update(status="cancelled")
            return GatewayVerifyResult(
                success=True, status_code=100, ref_id="RACE-REF", raw_response={"data": {"code": 100, "ref_id": "RACE-REF"}},
            )

        gateway = SimpleNamespace(verify_payment=cancel_during_verify)
        with patch("store.phase50_store_gateway.get_payment_gateway", return_value=gateway):
            self.client.get(reverse("store:gateway_callback", args=[payment.callback_token]), {
                "Status": "OK", "Authority": payment.authority,
            })
        payment.refresh_from_db()
        order.refresh_from_db()
        self.assertEqual(payment.status, "cancelled")
        self.assertEqual(order.payment_status, "pending")
        self.assertFalse(hasattr(order, "invoice"))

    def test_temporary_verify_failure_is_marked_for_operator_reconciliation(self):
        order = self._checkout(quantity=1)
        payment = StorePayment.objects.create(
            order=order,
            amount=order.total_amount,
            method="gateway",
            authority="AUTH-VERIFY-UNKNOWN",
            raw_response={"request_state": "ready", "gateway_amount": order.total_amount, "currency": "IRT"},
        )
        gateway = SimpleNamespace(verify_payment=lambda **kwargs: (_ for _ in ()).throw(PaymentGatewayTemporaryError("timeout")))
        with patch("store.phase50_store_gateway.get_payment_gateway", return_value=gateway):
            self.client.get(reverse("store:gateway_callback", args=[payment.callback_token]), {
                "Status": "OK", "Authority": payment.authority,
            })
        payment.refresh_from_db()
        self.assertEqual(payment.status, "pending")
        self.assertEqual(payment.raw_response["verify_state"], "unknown")

    def test_admin_can_retry_server_verification_for_saved_authority(self):
        order = self._checkout(quantity=1)
        payment = StorePayment.objects.create(
            order=order,
            amount=order.total_amount,
            method="gateway",
            authority="AUTH-VERIFY-UNKNOWN",
            raw_response={"request_state": "ready", "gateway_amount": order.total_amount, "currency": "IRT", "verify_state": "unknown"},
        )
        gateway = SimpleNamespace(verify_payment=lambda **kwargs: GatewayVerifyResult(
            success=True, status_code=100, ref_id="RECON-100", raw_response={"data": {"code": 100, "ref_id": "RECON-100"}},
        ))
        from django.contrib.auth import get_user_model

        admin_user = get_user_model().objects.create_superuser("gateway-reconcile-admin", "admin@example.test", "test-only-password")
        self.client.force_login(admin_user)
        with patch("store.phase50_store_gateway.get_payment_gateway", return_value=gateway) as get_gateway:
            response = self.client.post(reverse("admin:store_storepayment_changelist"), {
                "action": "retry_gateway_verification", "select_across": "0", "_selected_action": [str(payment.pk)],
            })
        self.assertEqual(response.status_code, 302)
        get_gateway.assert_called_once()
        payment.refresh_from_db()
        order.refresh_from_db()
        self.assertEqual(payment.status, "paid")
        self.assertEqual(payment.ref_id, "RECON-100")
        self.assertEqual(order.payment_status, "paid")
        self.assertEqual(order.events.filter(title="پرداخت سفارش تأیید شد").count(), 1)

    def test_customer_can_check_saved_gateway_payment_without_creating_an_attempt(self):
        order = self._checkout(quantity=1)
        payment = StorePayment.objects.create(
            order=order,
            amount=order.total_amount,
            method="gateway",
            authority="AUTH-CUSTOMER-CHECK",
            raw_response={"request_state": "ready", "gateway_amount": order.total_amount, "currency": "IRT"},
        )
        gateway = SimpleNamespace(verify_payment=lambda **kwargs: GatewayVerifyResult(
            success=True, status_code=100, ref_id="CUSTOMER-REF", raw_response={"data": {"code": 100, "ref_id": "CUSTOMER-REF"}},
        ))
        with patch("store.phase50_store_gateway.get_payment_gateway", return_value=gateway):
            response = self.client.post(reverse("store:gateway_check", args=[order.order_number]))
        self.assertRedirects(response, reverse("store:order_detail", args=[order.order_number]), fetch_redirect_response=False)
        payment.refresh_from_db()
        order.refresh_from_db()
        self.assertEqual(payment.status, "paid")
        self.assertEqual(payment.ref_id, "CUSTOMER-REF")
        self.assertEqual(order.payments.filter(method="gateway").count(), 1)

    def test_manual_payment_is_blocked_while_gateway_result_is_pending(self):
        order = self._checkout(quantity=1)
        payment = StorePayment.objects.create(
            order=order, amount=order.total_amount, method="gateway", status="pending",
            raw_response={"request_state": "unknown"},
        )
        response = self.client.get(reverse("store:manual_payment", args=[order.order_number]))
        self.assertRedirects(response, reverse("store:order_detail", args=[order.order_number]), fetch_redirect_response=False)
        payment.refresh_from_db()
        self.assertEqual(payment.method, "gateway")
        self.assertEqual(payment.status, "pending")

    def test_manual_payment_after_failed_gateway_keeps_gateway_attempt_immutable(self):
        order = self._checkout(quantity=1)
        gateway_payment = StorePayment.objects.create(
            order=order, amount=order.total_amount, method="gateway", status="failed",
            authority="AUTH-FAILED", raw_response={"request_state": "ready", "currency": "IRT"},
        )
        response = self.client.get(reverse("store:manual_payment", args=[order.order_number]))
        self.assertEqual(response.status_code, 200)
        form_payment = response.context["form"].instance
        self.assertNotEqual(form_payment.pk, gateway_payment.pk)
        gateway_payment.refresh_from_db()
        self.assertEqual(gateway_payment.method, "gateway")
        self.assertEqual(gateway_payment.status, "failed")

    def test_customer_cannot_reconcile_another_users_order(self):
        order = self._checkout(quantity=1)
        payment = StorePayment.objects.create(
            order=order, amount=order.total_amount, method="gateway", authority="OWNER-ONLY",
            raw_response={"gateway_amount": order.total_amount, "currency": "IRT"},
        )
        from django.contrib.auth import get_user_model

        other_user = get_user_model().objects.create_user("other-customer", password="test-only-password")
        self.client.force_login(other_user)
        with patch("store.phase50_store_gateway.get_payment_gateway") as get_gateway:
            response = self.client.post(reverse("store:gateway_check", args=[order.order_number]))
        self.assertEqual(response.status_code, 404)
        get_gateway.assert_not_called()
        payment.refresh_from_db()
        self.assertEqual(payment.status, "pending")

    def test_manual_receipt_under_review_cannot_be_replaced_from_old_form(self):
        order = self._checkout(quantity=1)
        payment = StorePayment.objects.get(order=order)
        payment.method = "bank_transfer"
        payment.status = "awaiting_review"
        payment.card_holder = "نام ثبت‌شده"
        payment.note = "رسید قبلی"
        payment.receipt_image = "receipts/existing.png"
        payment.save()
        with patch("store.operator_notifications.notify_payment_receipt"):
            response = self.client.post(reverse("store:manual_payment", args=[order.order_number]), {
                "card_holder": "نام جایگزین", "note": "تغییر رسید", "receipt_image": "receipts/new.png",
            })
        self.assertRedirects(response, reverse("store:order_detail", args=[order.order_number]), fetch_redirect_response=False)
        payment.refresh_from_db()
        self.assertEqual(payment.card_holder, "نام ثبت‌شده")
        self.assertEqual(payment.note, "رسید قبلی")
        self.assertEqual(payment.receipt_image.name, "receipts/existing.png")

    def test_success_page_explains_manual_receipt_is_not_yet_approved(self):
        order = self._checkout(quantity=1)
        order.payment_status = "awaiting_review"
        order.save(update_fields=["payment_status", "updated_at"])
        response = self.client.get(reverse("store:order_success", args=[order.order_number]))
        self.assertContains(response, "رسید پرداخت دریافت شد و در انتظار بررسی است")
        self.assertNotContains(response, "پرداخت تأیید شده است")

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

    def test_verify_unknown_does_not_send_customer_back_to_checkout(self):
        order = self._checkout(quantity=1)
        payment = StorePayment.objects.create(
            order=order,
            amount=order.total_amount,
            method="gateway",
            authority="AUTH-VERIFY-UNKNOWN",
            raw_response={
                "request_state": "ready",
                "verify_state": "unknown",
                "currency": "IRT",
                "gateway_amount": order.total_amount,
                "checkout_url": "https://sandbox.zarinpal.com/pg/StartPay/AUTH-VERIFY-UNKNOWN",
            },
        )
        response = self.client.get(reverse("store:gateway_start", args=[order.order_number]))
        self.assertRedirects(response, reverse("store:order_detail", args=[order.order_number]), fetch_redirect_response=False)
        payment.refresh_from_db()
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
