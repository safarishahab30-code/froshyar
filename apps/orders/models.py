from django.conf import settings
from django.db import models


class Order(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "در انتظار تأیید"
        CONFIRMED = "confirmed", "تأییدشده"
        CANCELLED = "cancelled", "لغوشده"

    seller = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="orders",
        verbose_name="فروشنده",
    )
    conversation = models.ForeignKey(
        "chat.Conversation",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="orders",
        verbose_name="گفتگو",
    )
    customer_key = models.CharField(max_length=100, verbose_name="شناسه مشتری")
    items = models.JSONField(default=list, verbose_name="اقلام سفارش")
    address = models.TextField(blank=True, verbose_name="آدرس")
    status = models.CharField(
        max_length=10, choices=Status.choices, default=Status.PENDING, verbose_name="وضعیت"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "سفارش"
        verbose_name_plural = "سفارش‌ها"
        ordering = ["-created_at"]

    def __str__(self):
        return f"سفارش #{self.pk} - {self.customer_key}"
