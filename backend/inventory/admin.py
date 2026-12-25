
from django.contrib import admin
from .models import Category, Equipment, Request, RequestItem


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)


@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
        "category",
        "total_quantity",
        "available_quantity",
    )
    list_filter = ("category",)
    search_fields = ("name",)


class RequestItemInline(admin.TabularInline):
    model = RequestItem
    extra = 1


@admin.register(Request)
class RequestAdmin(admin.ModelAdmin):
    list_display = ("id", "employee", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("employee__username",)
    inlines = [RequestItemInline]


@admin.register(RequestItem)
class RequestItemAdmin(admin.ModelAdmin):
    list_display = ("id", "request", "equipment", "quantity")
