from __future__ import annotations

from decimal import Decimal

from django.contrib.admin.models import LogEntry
from django.contrib.auth import get_user_model
from django.test import TestCase, override_settings
from django.urls import reverse

from website.models import SiteSetting
from website.payment_gateways.registry import gateway_configuration_status, get_payment_gateway


@override_settings(
    SECRET_KEY="test-only-stable-key-for-zarinpal-admin-encryption",
    PAYMENT_GATEWAY_ENABLED=False,
    ZARINPAL_MERCHANT_ID="",
)
class ZarinPalAdminSettingsTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.admin = User.objects.create_superuser(
            username="zarinpal-settings-admin",
            email="zarinpal-settings@example.test",
            password="test-only-password",
        )
        self.client.force_login(self.admin)
        self.url = reverse("admin:website_sitesetting_payment_setup")
        self.site = SiteSetting.objects.create(online_payment_enabled=False)

    def _post(self, **overrides):
        data = {
            "gateway_name": "زرین‌پال فروشگاه",
            "description": "پرداخت آنلاین سایت",
            "minimum_toman": "500000",
            "maximum_toman": "1000000000",
            "currency": "IRT",
            "fee_percent": "1.00",
            "enabled": "on",
            "sandbox": "on",
            "is_default": "on",
            "merchant_id": "merchant-secret-test-1234",
        }
        data.update(overrides)
        return self.client.post(self.url, data)

    def test_admin_saves_config_and_merchant_ciphertext_never_renders(self):
        response = self._post()
        self.assertRedirects(response, self.url, fetch_redirect_response=False)
        self.site.refresh_from_db()
        ciphertext = self.site.online_payment_merchant_encrypted
        self.assertTrue(ciphertext.startswith("v1:"))
        self.assertNotIn("merchant-secret-test-1234", ciphertext)
        self.assertEqual(self.site.get_online_payment_merchant_id(), "merchant-secret-test-1234")
        self.assertEqual(self.site.online_payment_title, "زرین‌پال فروشگاه")
        self.assertEqual(self.site.online_payment_maximum_toman, 1_000_000_000)
        self.assertEqual(self.site.online_payment_fee_percent, Decimal("1.00"))
        self.assertTrue(self.site.online_payment_sandbox)
        self.assertTrue(self.site.online_payment_is_default)

        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, "merchant-secret-test-1234")
        self.assertContains(response, "merc…1234")
        self.assertContains(response, "حالت تست (Sandbox)")
        self.assertFalse(LogEntry.objects.filter(change_message__contains="merchant-secret-test-1234").exists())
        log = LogEntry.objects.filter(object_id=str(self.site.pk)).latest("action_time")
        self.assertIn("شناسه پذیرنده تغییر/حذف شد", log.change_message)
        self.assertIn("online_payment_enabled", log.change_message)
        self.assertIn("online_payment_description", log.change_message)
        self.assertNotIn("online_payment_fee_percent", log.change_message)

    def test_blank_merchant_field_keeps_existing_secret(self):
        self.site.set_online_payment_merchant_id("old-merchant-secret-1234")
        self.site.save()
        response = self._post(merchant_id="", maximum_toman="")
        self.assertRedirects(response, self.url, fetch_redirect_response=False)
        self.site.refresh_from_db()
        self.assertEqual(self.site.get_online_payment_merchant_id(), "old-merchant-secret-1234")
        self.assertIsNone(self.site.online_payment_maximum_toman)

    def test_explicit_clear_disables_gateway_if_no_new_merchant_is_supplied(self):
        self.site.set_online_payment_merchant_id("old-merchant-secret-1234")
        self.site.online_payment_enabled = True
        self.site.save()
        response = self._post(merchant_id="", clear_merchant_id="on", enabled="")
        self.assertRedirects(response, self.url, fetch_redirect_response=False)
        self.site.refresh_from_db()
        self.assertEqual(self.site.online_payment_merchant_encrypted, "")
        self.assertFalse(self.site.online_payment_enabled)

    def test_enabled_gateway_requires_merchant_and_valid_limits(self):
        response = self._post(merchant_id="", maximum_toman="1000")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "برای فعال‌کردن درگاه ابتدا شناسه پذیرنده را ثبت کنید")
        self.assertEqual(self.site.online_payment_merchant_encrypted, "")

        response = self._post(minimum_toman="5000", maximum_toman="1000")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "حداکثر مبلغ باید برابر یا بیشتر از حداقل مبلغ باشد")
        self.assertEqual(self.site.online_payment_merchant_encrypted, "")

    def test_live_payments_cannot_be_enabled_from_regular_settings_form(self):
        response = self._post(sandbox="", confirm_live_mode="")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "فعال‌سازی پرداخت واقعی از این فرم مجاز نیست")
        self.site.refresh_from_db()
        self.assertEqual(self.site.online_payment_merchant_encrypted, "")
        self.assertFalse(self.site.online_payment_enabled)

    def test_regular_settings_form_cannot_store_live_mode_even_when_gateway_is_disabled(self):
        response = self._post(sandbox="", enabled="")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "حالت Live فقط از گردش مجزای فعال‌سازی قابل تنظیم است")
        self.site.refresh_from_db()
        self.assertTrue(self.site.online_payment_sandbox)
        self.assertFalse(self.site.online_payment_enabled)
        self.assertEqual(self.site.online_payment_merchant_encrypted, "")

    def test_admin_database_configuration_works_without_environment_merchant_or_enable_flag(self):
        self.site.set_online_payment_merchant_id("merchant-secret-test-1234")
        self.site.online_payment_enabled = True
        self.site.online_payment_sandbox = True
        self.site.online_payment_currency = "IRR"
        self.site.save()

        ready, _reason = gateway_configuration_status(self.site)
        self.assertTrue(ready)
        gateway = get_payment_gateway(self.site)
        self.assertEqual(gateway.merchant_id, "merchant-secret-test-1234")
        self.assertTrue(gateway.sandbox)
        self.assertEqual(gateway.currency, "IRR")

    def test_invalid_ciphertext_fails_closed(self):
        self.site.online_payment_merchant_encrypted = "v1:tampered-ciphertext"
        self.site.online_payment_enabled = True
        self.site.save()
        ready, reason = gateway_configuration_status(self.site)
        self.assertFalse(ready)
        self.assertIn("قابل بازگشایی نیست", reason)

    def test_payment_attempt_gateway_config_is_encrypted_and_immutable(self):
        from website.payment_secret_storage import encrypt_payment_config
        from website.payment_gateways.registry import get_payment_gateway_for_attempt

        token = encrypt_payment_config("merchant-original-1234", sandbox=True, currency="IRR")
        self.site.set_online_payment_merchant_id("merchant-replacement-5678")
        self.site.online_payment_sandbox = False
        self.site.save()
        self.assertNotIn("merchant-original-1234", token)
        gateway = get_payment_gateway_for_attempt(token)
        self.assertEqual(gateway.merchant_id, "merchant-original-1234")
        self.assertTrue(gateway.sandbox)
        self.assertEqual(gateway.currency, "IRR")

    def test_gateway_ciphertext_can_be_read_during_planned_secret_key_rotation(self):
        from website.payment_secret_storage import decrypt_gateway_secret, encrypt_gateway_secret

        with override_settings(SECRET_KEY="previous-stable-key-for-rotation-test"):
            ciphertext = encrypt_gateway_secret("merchant-rotation-test-1234")
        with override_settings(
            SECRET_KEY="new-stable-key-for-rotation-test",
            SECRET_KEY_FALLBACKS=["previous-stable-key-for-rotation-test"],
        ):
            self.assertEqual(decrypt_gateway_secret(ciphertext), "merchant-rotation-test-1234")

    def test_reentering_same_admin_credential_reencrypts_it_with_rotated_secret_key(self):
        from website.payment_secret_storage import decrypt_gateway_secret

        old_key = "previous-stable-key-for-admin-reencryption-test"
        new_key = "new-stable-key-for-admin-reencryption-test"
        merchant_id = "merchant-same-value-rotation-1234"
        with override_settings(SECRET_KEY=old_key):
            self.site.set_online_payment_merchant_id(merchant_id)
            self.site.save()
            old_ciphertext = self.site.online_payment_merchant_encrypted

        with override_settings(SECRET_KEY=new_key, SECRET_KEY_FALLBACKS=[old_key]):
            self.client.force_login(self.admin)
            response = self._post(merchant_id=merchant_id)
            self.assertRedirects(response, self.url, fetch_redirect_response=False)
            self.site.refresh_from_db()
            self.assertNotEqual(self.site.online_payment_merchant_encrypted, old_ciphertext)
            self.assertEqual(decrypt_gateway_secret(self.site.online_payment_merchant_encrypted), merchant_id)
