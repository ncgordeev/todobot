from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ("username", "telegram_id", "telegram_username", "is_active")
    search_fields = ("username", "telegram_username")
