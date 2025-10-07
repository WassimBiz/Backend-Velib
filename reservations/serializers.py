from rest_framework import serializers
from .models import Reservation

class ReservationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reservation
        fields = ['id', 'station_name', 'bike_id', 'reservation_date', 'is_cancelled', 'availability', 'velib', 'stationnement', 'price_per_hour']
