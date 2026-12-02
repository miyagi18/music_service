from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from user_requests.models import Request
from .models import User


class RequestInline(admin.TabularInline):
    model = Request
    extra = 0
    fields = ("query", "status", "created_at")
    readonly_fields = ("query", "status", "created_at")
    show_change_link = True


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = (
        "id",
        "username",
        "name",
        "email",
        "city",
        "is_staff",
        "is_active",
    )
    list_display_links = ("id", "username")
    search_fields = ("username", "name", "email", "city")
    ordering = ("username",)
    list_per_page = 20
    inlines = (RequestInline,)

    fieldsets = UserAdmin.fieldsets + (
        ("Данные профиля Music Service", {"fields": ("name", "city")}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (
            "Данные профиля Music Service",
            {"fields": ("name", "email", "city")},
        ),
    )
