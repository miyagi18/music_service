from django.contrib import admin
from .models import Request


class RequestInline(admin.TabularInline):
    model = Request
    extra = 0
    fields = ("query", "status", "created_at")


@admin.register(Request)
class RequestAdmin(admin.ModelAdmin):
    list_display = ("id", "query", "user", "status", "created_at")
    list_display_links = ("id", "query")
    # Ищем по тексту заявки и по логину пользователя (username)
    search_fields = ("query", "user__username")
    list_filter = ("status", "created_at")
    ordering = ("-created_at",)
    list_select_related = ("user",)
