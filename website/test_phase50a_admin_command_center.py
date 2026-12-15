from types import SimpleNamespace

from django.contrib import admin
from django.contrib.auth import get_user_model
from django.test import RequestFactory, TestCase, override_settings
from django.urls import reverse

from store.models import (
    AffiliatePayout,
    BambuFilamentCatalogItem,
    BambuFilamentPriceHistory,
    CostEntry,
    ExchangeRateSnapshot,
    ExternalSourceFetchLog,
    FilamentPurchase,
    MaterialMarketPriceSnapshot,
    ProductionJob,
    StoreOrder,
    StorePayment,
)
from website.models import Payment, PaymentLedgerEntry


class Phase50AAdminCommandCenterTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.admin_user = User.objects.create_superuser(
            username="phase50-admin",
            email="phase50@example.com",
            password="safe-test-password",
        )

    @override_settings(
        PAYMENT_GATEWAY_ENABLED=False,
        PAYMENT_GATEWAY_PROVIDER="zarinpal",
        ZARINPAL_MERCHANT_ID="",
        ZARINPAL_SANDBOX=True,
        ZARINPAL_CURRENCY="IRT",
    )
    def test_payment_setup_admin_page_is_actionable_and_secret_safe(self):
        from website.models import SiteSetting

        SiteSetting.objects.create(online_payment_enabled=True, online_payment_provider="zarinpal")
        self.client.force_login(self.admin_user)
        response = self.client.get(reverse("admin:website_sitesetting_payment_setup"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "تنظیمات درگاه پرداخت زرین‌پال")
        self.assertContains(response, "شناسه پذیرنده زرین‌پال")
        self.assertContains(response, "Sandbox")
        self.assertContains(response, "پیش‌فاکتور خدمات")
        self.assertContains(response, "محصولات فروشگاه")
        self.assertContains(response, "ذخیره تنظیمات درگاه")
        self.assertNotContains(response, "5a93b2e4")
        self.assertNotContains(response, "ZARINPAL_ACCESS_TOKEN")

    def test_payment_setup_requires_admin_authentication(self):
        response = self.client.get(reverse("admin:website_sitesetting_payment_setup"))
        self.assertEqual(response.status_code, 302)
        self.assertIn("/admin/login/", response["Location"])

    def test_command_center_requires_admin_authentication(self):
        response = self.client.get(reverse("phase50_admin_command_center"))
        self.assertEqual(response.status_code, 302)
        self.assertIn("/admin/login/", response["Location"])

    def test_superuser_sees_business_oriented_command_center(self):
        self.client.force_login(self.admin_user)
        response = self.client.get(reverse("phase50_admin_command_center"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "مرکز مالی، فروش و عملیات")
        self.assertContains(response, reverse("admin:website_sitesetting_payment_setup"))
        self.assertContains(response, "فروش")
        self.assertContains(response, "خزانه‌داری")
        self.assertContains(response, "حسابداری و دفاتر موجود")
        self.assertContains(response, "خرید و تأمین")
        self.assertContains(response, "انبار و تولید")
        self.assertContains(response, "دریافت‌های خدمات")
        self.assertContains(response, "پرداخت‌های فروشگاه")
        self.assertContains(response, "تنظیمات کارت‌به‌کارت")
        self.assertContains(response, "آمادگی پرداخت")
        self.assertContains(response, "دفتر رخدادهای پرداخت خدمات")
        self.assertContains(response, "خریدهای فیلامنت")
        self.assertContains(response, "کدینگ حساب‌ها: کل / معین / تفصیلی")

    @override_settings(
        PAYMENT_GATEWAY_ENABLED=False,
        ZARINPAL_MERCHANT_ID="",
        ZARINPAL_SANDBOX=False,
        ZARINPAL_CURRENCY="IRT",
    )
    def test_payment_readiness_panel_is_secret_safe_and_reports_manual_state(self):
        from store.phase50_commerce_policy import StorePaymentSettings

        StorePaymentSettings.objects.create(
            title="پرداخت دستی تست",
            account_holder="Test Operator",
            card_number="0000000000000000",
            is_active=True,
        )
        self.client.force_login(self.admin_user)
        response = self.client.get(reverse("phase50_admin_command_center"))

        self.assertEqual(response.status_code, 200)
        readiness = response.context["phase50_payment_readiness"]
        self.assertFalse(readiness["gateway_ready"])
        self.assertFalse(readiness["merchant_configured"])
        self.assertTrue(readiness["manual_configured"])
        self.assertTrue(readiness["manual_active"])
        self.assertEqual(readiness["currency"], "IRT")
        self.assertContains(response, "آمادگی پرداخت")
        self.assertContains(response, "فعال و آماده")
        self.assertNotContains(response, "0000000000000000")

    def test_phase50a_admin_navigation_contract_uses_timezone_safe_date_filters(self):
        contracts = {
            Payment: "created_at",
            PaymentLedgerEntry: "created_at",
            StorePayment: "created_at",
            StoreOrder: "created_at",
            FilamentPurchase: "purchased_at",
            CostEntry: "incurred_at",
            ProductionJob: "created_at",
            AffiliatePayout: "requested_at",
            ExchangeRateSnapshot: "observed_at",
            MaterialMarketPriceSnapshot: "observed_at",
            ExternalSourceFetchLog: "created_at",
            BambuFilamentCatalogItem: "last_seen_at",
            BambuFilamentPriceHistory: "observed_at",
        }
        self.client.force_login(self.admin_user)
        for model, expected_date_filter in contracts.items():
            with self.subTest(model=model.__name__):
                model_admin = admin.site._registry.get(model)
                self.assertIsNotNone(model_admin)
                self.assertIsNone(model_admin.date_hierarchy)
                self.assertIn(expected_date_filter, model_admin.list_filter)
                if model in {
                    Payment,
                    PaymentLedgerEntry,
                    StorePayment,
                    StoreOrder,
                    FilamentPurchase,
                    CostEntry,
                    ProductionJob,
                    AffiliatePayout,
                }:
                    self.assertEqual(model_admin.list_per_page, 50)
                route = reverse(
                    f"admin:{model._meta.app_label}_{model._meta.model_name}_changelist"
                )
                response = self.client.get(route)
                self.assertEqual(response.status_code, 200)

    def test_direct_changelist_view_render_matches_readonly_production_smoke(self):
        models = (
            Payment,
            PaymentLedgerEntry,
            StorePayment,
            StoreOrder,
            FilamentPurchase,
            CostEntry,
            ProductionJob,
            AffiliatePayout,
            ExchangeRateSnapshot,
            MaterialMarketPriceSnapshot,
            ExternalSourceFetchLog,
            BambuFilamentCatalogItem,
            BambuFilamentPriceHistory,
        )
        factory = RequestFactory()
        for model in models:
            with self.subTest(model=model.__name__):
                model_admin = admin.site._registry[model]
                request = factory.get(
                    f"/admin/{model._meta.app_label}/{model._meta.model_name}/"
                )
                request.user = self.admin_user
                request.session = {}
                request._messages = []
                response = model_admin.changelist_view(request)
                response.render()
                self.assertEqual(response.status_code, 200)

    def test_existing_order_and_production_profit_columns_render(self):
        self.client.force_login(self.admin_user)
        order_admin = admin.site._registry[StoreOrder]
        order_profit = order_admin._phase8_profit(
            SimpleNamespace(production_job=SimpleNamespace(net_profit=1234))
        )
        self.assertEqual(order_profit, "1,234 تومان")

        production_admin = admin.site._registry[ProductionJob]
        profit_html = production_admin.net_profit_display(SimpleNamespace(net_profit=1234))
        self.assertIn("1,234 تومان", str(profit_html))

    def test_admin_base_loads_phase50_sidebar_entry_script(self):
        self.client.force_login(self.admin_user)
        response = self.client.get(reverse("admin:index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "phase50a-admin-command-center.js")
