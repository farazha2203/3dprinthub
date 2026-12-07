from django.db import migrations
from django.utils import timezone


def reconcile_delivered_journeys(apps, schema_editor):
    Delivery = apps.get_model("website", "ServiceOrderDelivery")
    Step = apps.get_model("website", "OrderJourneyStep")
    Event = apps.get_model("website", "OrderJourneyEvent")
    db = schema_editor.connection.alias

    deliveries = Delivery.objects.using(db).filter(status="delivered").exclude(order__status="cancelled").iterator(chunk_size=500)
    for delivery in deliveries:
        steps = list(
            Step.objects.using(db).filter(order_id=delivery.order_id).order_by("number", "id")
        )
        if len(steps) != 7:
            continue
        changed = any(step.status != "completed" for step in steps)
        if delivery.delivered_at and steps[-1].completed_at != delivery.delivered_at:
            changed = True
        if not changed:
            continue

        now = timezone.now()
        for step in steps:
            step.status = "completed"
            if step.number == 7 and delivery.delivered_at:
                step.completed_at = delivery.delivered_at
            step.updated_at = now
        Step.objects.using(db).bulk_update(steps, ["status", "completed_at", "updated_at"])
        Event.objects.using(db).create(
            order_id=delivery.order_id,
            step_id=steps[-1].pk,
            actor_id=None,
            event_type="edited",
            internal_message=(
                "Journey stages reconciled from the authoritative historical delivery record."
            ),
            metadata={
                "source": "service_order_delivery",
                "delivery_status": delivery.status,
                "delivered_at": delivery.delivered_at.isoformat() if delivery.delivered_at else None,
            },
        )


class Migration(migrations.Migration):
    dependencies = [("website", "0029_phase50_a2u_order_journey")]
    operations = [migrations.RunPython(reconcile_delivered_journeys, migrations.RunPython.noop)]
