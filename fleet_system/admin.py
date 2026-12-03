from django.contrib import admin
from .models import *

# Register your models here.
admin.site.register(Vehicle)
admin.site.register(Driver)
admin.site.register(Route)

@admin.register(Trip)
class TripAdmin(admin.ModelAdmin):
    list_display = ["trip_date", "vechicle", "driver", "route", "purpose_of_trip"]