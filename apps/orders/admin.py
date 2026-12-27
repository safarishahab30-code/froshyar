from django.contrib import admin

from .models import Order


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "customer_key", "seller", "status", "created_at")
    list_filter = ("status", "seller")
    list_editable = ("status",)
