from django.conf import settings
from django.db import models


class Product(models.Model):
    seller = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="products",
        verbose_name="فروشنده",
    )
    name = models.CharField(max_length=200, verbose_name="نام محصول")
    price = models.PositiveBigIntegerField(verbose_name="قیمت (تومان)")
    stock = models.PositiveIntegerField(default=0, verbose_name="موجودی")
    variants = models.JSONField(default=list, blank=True, verbose_name="تنوع‌ها (سایز/رنگ)")
    description = models.TextField(blank=True, verbose_name="توضیحات")
    is_active = models.BooleanField(default=True, verbose_name="فعال")

    class Meta:
        verbose_name = "محصول"
        verbose_name_plural = "محصولات"
        ordering = ["name"]

    def __str__(self):
        return f"{self.name} ({self.price:,} تومان)"
