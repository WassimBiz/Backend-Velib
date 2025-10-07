from django.contrib import admin
from .models import Reservation

class ReservationAdmin(admin.ModelAdmin):
    list_display = ('id', 'bike_id', 'reservation_date', 'is_cancelled', 'availability')
    list_filter = ('reservation_date', 'is_cancelled', 'availability')
    search_fields = ('station_name', 'bike_id')

admin.site.register(Reservation, ReservationAdmin)
