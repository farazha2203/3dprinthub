from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from store.models import ShippingMethod

from .models import (
    CustomerProfile, Order, OrderJourneyEvent, OrderJourneyStep, Quote, ServiceOrderDelivery,
)
from .order_journey import legacy_completed_count, request_customer_action
from .tests import WebsiteTestHelpers


class OrderJourneyPresentationTests(TestCase, WebsiteTestHelpers):
    def setUp(self):
        self.customer = self.create_user(phone="09128880001")
        self.material = self.create_material()
        self.order = self.create_order(
            customer=self.customer,
            material=self.material,
            phone=self.customer.username,
        )

    def test_new_order_has_numbered_stages_and_customer_can_see_them(self):
        steps = list(self.order.journey_steps.all())

        self.assertEqual(len(steps), 7)
        self.assertEqual([step.number for step in steps], list(range(1, 8)))
        self.assertEqual(steps[0].status, "in_progress")
        self.assertTrue(all(step.status == "pending" for step in steps[1:]))

        self.client.login(username=self.customer.username, password="StrongPass123!")
        response = self.client.get(
            reverse("website:customer_order_detail", kwargs={"order_id": self.order.pk})
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "مسیر مرحله‌ای تحویل سفارش")
        self.assertContains(response, steps[0].title)
        self.assertContains(response, "در حال انجام")
        self.assertContains(response, 'aria-label="پیشرفت مسیر سفارش"')
        self.assertContains(response, 'data-step-status="in_progress"')
        self.assertEqual(response.context["journey_progress_percent"], 0)
        self.assertEqual(response.context["journey_step_count"], 7)

    def test_customer_journey_shows_completion_and_never_renders_internal_notes(self):
        for step in self.order.journey_steps.all():
            step.status = "completed"
            step.internal_note = "یادداشت محرمانه تیم"
            step.save(update_fields=["status", "internal_note", "updated_at"])

        self.client.login(username=self.customer.username, password="StrongPass123!")
        response = self.client.get(
            reverse("website:customer_order_detail", kwargs={"order_id": self.order.pk})
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "مسیر سفارش تکمیل شده")
        self.assertContains(response, 'data-step-status="completed"', count=7)
        self.assertNotContains(response, "یادداشت محرمانه تیم")

    def test_migration_seeds_conservative_journey_for_existing_orders(self):
        old_status = self.order.status
        self.order.journey_steps.all().delete()
        OrderJourneyEvent.objects.filter(order=self.order).delete()
        self.order.status = "in_progress"
        self.order.save(update_fields=["status"])
        Quote.objects.create(order=self.order, status="accepted", pricing_snapshot_total=100000)
        from importlib import import_module
        journey_migration = import_module("website.migrations.0029_phase50_a2u_order_journey")
        from django.db import connection
        from django.db.migrations.executor import MigrationExecutor
        executor = MigrationExecutor(connection)
        historical_apps = executor.loader.project_state([("website", "0029_phase50_a2u_order_journey")]).apps
        journey_migration.seed_existing_orders(historical_apps, type("SchemaEditor", (), {"connection": connection})())

        steps = list(self.order.journey_steps.order_by("number").values_list("status", flat=True))
        self.assertEqual(steps, ["completed", "completed", "in_progress", "pending", "pending", "pending", "pending"])
        self.assertEqual(OrderJourneyEvent.objects.filter(order=self.order).count(), 1)
        self.order.status = old_status

    def test_delivered_legacy_order_reconciles_all_steps_and_appends_audit_event(self):
        delivery_time = timezone.now()
        pickup, _ = ShippingMethod.objects.update_or_create(
            code="pickup", defaults={"title": "Customer pickup", "is_active": True}
        )
        ServiceOrderDelivery.objects.bulk_create([ServiceOrderDelivery(
            order_id=self.order.pk, shipping_method_id=pickup.pk,
            status="delivered", delivered_at=delivery_time,
        )])

        from importlib import import_module
        from django.db import connection
        from django.db.migrations.executor import MigrationExecutor
        migration = import_module("website.migrations.0030_reconcile_delivered_order_journey")
        executor = MigrationExecutor(connection)
        historical_apps = executor.loader.project_state([
            ("website", "0030_reconcile_delivered_order_journey")
        ]).apps
        schema_editor = type("SchemaEditor", (), {"connection": connection})()
        migration.reconcile_delivered_journeys(historical_apps, schema_editor)

        statuses = list(self.order.journey_steps.order_by("number").values_list("status", flat=True))
        self.assertEqual(statuses, ["completed"] * 7)
        self.assertEqual(
            self.order.journey_steps.get(number=7).completed_at,
            delivery_time,
        )
        event = OrderJourneyEvent.objects.filter(order=self.order).latest("created_at", "id")
        self.assertEqual(event.event_type, "edited")
        self.assertEqual(event.metadata["source"], "service_order_delivery")
        self.assertIn("historical delivery", event.internal_message.lower())
        event_count = OrderJourneyEvent.objects.filter(order=self.order).count()

        migration.reconcile_delivered_journeys(historical_apps, schema_editor)
        self.assertEqual(OrderJourneyEvent.objects.filter(order=self.order).count(), event_count)

    def test_admin_order_change_page_renders_journey_progress_without_replacing_order_form(self):
        admin = User.objects.create_superuser(
            username="journey-admin",
            email="journey-admin@example.test",
            password="StrongPass123!",
        )
        self.client.login(username=admin.username, password="StrongPass123!")

        response = self.client.get(
            reverse("admin:website_order_change", args=[self.order.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "مسیر مرحله‌ای تحویل سفارش")
        self.assertContains(response, self.order.first_name)
        self.assertContains(response, self.order.last_name)


class OrderJourneyPaymentTests(TestCase, WebsiteTestHelpers):
    def setUp(self):
        self.customer = self.create_user(phone="09128880002")
        self.material = self.create_material()
        self.order = self.create_order(
            customer=self.customer,
            material=self.material,
            phone=self.customer.username,
        )

    def test_extra_payment_request_cannot_change_frozen_quote_or_existing_payment_capacity(self):
        admin = User.objects.create_superuser(
            username="journey-payment-admin",
            email="journey-payment-admin@example.test",
            password="StrongPass123!",
        )
        quote = Quote.objects.create(
            order=self.order,
            status="accepted",
            pricing_snapshot_total=100000,
        )
        step = self.order.journey_steps.get(number=1)
        step.action_type = "payment"
        step.requested_amount = 25000
        step.save(update_fields=["action_type", "requested_amount", "updated_at"])

        with self.assertRaisesMessage(ValidationError, "درخواست هزینهٔ اضافه فعلاً از ویزارد قابل پرداخت نیست"):
            request_customer_action(step, admin)
        quote.refresh_from_db()

        self.assertEqual(quote.total_price, 100000)
        self.assertEqual(quote.effective_total_price, 100000)
        self.assertEqual(quote.available_payment_amount, 100000)
        self.assertFalse(step.charge_active)

    def test_legacy_status_mapping_does_not_invent_delivery_history(self):
        self.assertEqual(legacy_completed_count(self.order, quote_status="sent"), 0)
        self.assertEqual(legacy_completed_count(self.order, quote_status="accepted"), 2)
        self.order.status = "in_progress"
        self.assertEqual(legacy_completed_count(self.order, quote_status="accepted"), 2)
        self.order.status = "done"
        self.assertEqual(legacy_completed_count(self.order, quote_status="accepted"), 7)
        self.order.status = "cancelled"
        self.assertEqual(legacy_completed_count(self.order, quote_status="accepted"), 0)
        self.order.status = "paid"
        self.assertEqual(
            legacy_completed_count(self.order, quote_status="accepted", delivery_status="delivered"),
            7,
        )


    def test_only_order_owner_can_submit_the_active_customer_response(self):
        step = self.order.journey_steps.get(number=1)
        step.action_type = "response"
        step.save(update_fields=["action_type", "updated_at"])
        staff = User.objects.create_user(
            username="journey-staff",
            password="StrongPass123!",
            is_staff=True,
        )
        request_customer_action(step, staff)

        other_customer = self.create_user(phone="09128880003")
        url = reverse("website:customer_order_journey_response", args=[self.order.pk])
        self.client.login(username=other_customer.username, password="StrongPass123!")
        forbidden = self.client.post(url, {"response": "پاسخ اشتباه"})
        self.assertEqual(forbidden.status_code, 404)

        self.client.login(username=self.customer.username, password="StrongPass123!")
        accepted = self.client.post(url, {"response": "بله، تأیید می‌کنم"})
        self.assertEqual(accepted.status_code, 302)
        step.refresh_from_db()
        self.assertEqual(step.status, "customer_replied")
        self.assertEqual(step.customer_response, "بله، تأیید می‌کنم")
