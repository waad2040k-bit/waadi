# accounts/admin.py
from django.contrib import admin
from .models import Profile, Address


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "phone")
    search_fields = ("user__username", "user__email", "phone")
    list_select_related = ("user",)


@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "full_name", "phone", "city", "is_default", "created_at")
    list_filter = ("city", "is_default", "created_at")
    search_fields = ("full_name", "phone", "city", "user__username", "user__email")
    list_select_related = ("user",)
