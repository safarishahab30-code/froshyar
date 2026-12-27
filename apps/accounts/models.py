from django.contrib.auth.models import AbstractUser
from django.db import models
import uuid


class User(AbstractUser):
    is_seller = models.BooleanField(default=True, verbose_name="فروشنده است")

    class Meta:
        verbose_name = "کاربر"
        verbose_name_plural = "کاربران"


class SellerProfile(models.Model):
    user = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name="profile", verbose_name="کاربر"
    )
    shop_name = models.CharField(max_length=120, verbose_name="نام فروشگاه")
    phone = models.CharField(max_length=20, blank=True, verbose_name="تلفن")
    address = models.TextField(blank=True, verbose_name="آدرس")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "پروفایل فروشنده"
        verbose_name_plural = "پروفایل فروشندگان"

    def __str__(self):
        return self.shop_name


class SellerSettings(models.Model):
    class Tone(models.TextChoices):
        FRIENDLY = "friendly", "خودی و صمیمی"
        FORMAL = "formal", "رسمی"
        SHORT = "short", "کوتاه و مختصر"

    user = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name="settings", verbose_name="فروشنده"
    )
    widget_key = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    tone = models.CharField(max_length=10, choices=Tone.choices, default=Tone.FRIENDLY, verbose_name="لحن")
    welcome_msg = models.CharField(
        max_length=200,
        default="سلام! چه کمکی می‌تونم بکنم؟",
        verbose_name="پیام خوش‌آمد",
    )
    escalation_threshold = models.FloatField(
        default=0.5, verbose_name="آستانه ارجاع به فروشنده"
    )

    class Meta:
        verbose_name = "تنظیمات فروشنده"
        verbose_name_plural = "تنظیمات فروشندگان"

    def __str__(self):
        return f"تنظیمات {self.user}"
