from django.conf import settings
from django.db import models


class Conversation(models.Model):
    seller = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="conversations",
        verbose_name="فروشنده",
    )
    customer_key = models.CharField(max_length=100, verbose_name="شناسه مشتری")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "گفتگو"
        verbose_name_plural = "گفتگوها"
        constraints = [
            models.UniqueConstraint(
                fields=["seller", "customer_key"], name="unique_conversation_per_seller"
            )
        ]
        ordering = ["-updated_at"]

    def __str__(self):
        return f"{self.customer_key} @ {self.seller}"


class Message(models.Model):
    class Role(models.TextChoices):
        CUSTOMER = "customer", "مشتری"
        ASSISTANT = "assistant", "دستیار"

    conversation = models.ForeignKey(
        Conversation, on_delete=models.CASCADE, related_name="messages", verbose_name="گفتگو"
    )
    role = models.CharField(max_length=10, choices=Role.choices, verbose_name="نقش")
    content = models.TextField(verbose_name="متن")
    confident = models.BooleanField(null=True, blank=True, verbose_name="پاسخ مطمئن بود؟")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "پیام"
        verbose_name_plural = "پیام‌ها"
        ordering = ["created_at"]

    def __str__(self):
        return f"{self.role}: {self.content[:40]}"
