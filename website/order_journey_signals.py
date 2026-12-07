from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Order
from .order_journey import seed_order_journey


@receiver(post_save, sender=Order)
def initialize_order_journey(sender, instance, created, **kwargs):
    if created:
        seed_order_journey(instance)
