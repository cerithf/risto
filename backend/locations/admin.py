from django.contrib import admin

from .models import Location, OpeningHours


class OpeningHoursInline(admin.TabularInline):
    model = OpeningHours
    extra = 1


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ("name", "city", "postcode", "capacity")
    search_fields = ("name", "city", "postcode")
    inlines = [OpeningHoursInline]
