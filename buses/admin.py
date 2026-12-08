from django.contrib import admin
from .models import Bus


@admin.register(Bus)
class BusAdmin(admin.ModelAdmin):
    list_display = ("bus_number", "route", "driver_name", "capacity")
    search_fields = ("bus_number", "route", "driver_name")
