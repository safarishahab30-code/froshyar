from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import SellerProfile, SellerSettings, User


@receiver(post_save, sender=User)
def create_seller_objects(sender, instance, created, **kwargs):
    if created:
        SellerSettings.objects.get_or_create(user=instance)
        SellerProfile.objects.get_or_create(user=instance, defaults={"shop_name": ""})
