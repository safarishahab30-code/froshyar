from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import SellerProfile, SellerSettings, User


@admin.register(User)
class SellerUserAdmin(UserAdmin):
    list_display = ("username", "email", "is_seller", "is_staff")
    fieldsets = UserAdmin.fieldsets + (("فروشنده", {"fields": ("is_seller",)}),)


@admin.register(SellerProfile)
class SellerProfileAdmin(admin.ModelAdmin):
    list_display = ("shop_name", "user", "phone")


@admin.register(SellerSettings)
class SellerSettingsAdmin(admin.ModelAdmin):
    list_display = ("user", "tone", "escalation_threshold", "widget_key")
    readonly_fields = ("widget_key",)
