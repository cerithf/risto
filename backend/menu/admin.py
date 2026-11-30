from django.contrib import admin

from .models import MenuCategory, MenuItem


@admin.register(MenuCategory)
class MenuCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "display_order")
    list_editable = ("display_order",)


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "category",
        "price",
        "is_vegetarian",
        "is_vegan",
        "is_gluten_free",
        "is_available",
    )
    list_editable = ("price", "is_available")
    list_filter = (
        "category",
        "is_vegetarian",
        "is_vegan",
        "is_gluten_free",
        "is_available",
    )
    search_fields = ("name", "description")
