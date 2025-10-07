
from django.db import models
from Velib.models import Velib
from stationnement.models import Stationnement

class Reservation(models.Model):
    station_name = models.CharField(max_length=100)
    bike_id = models.BigIntegerField()
    reservation_date = models.DateField(null=True, blank=True)
    is_cancelled = models.BooleanField(default=False)
    availability = models.BooleanField(default=True)
    velib = models.ForeignKey(Velib, on_delete=models.CASCADE, related_name='reservations', null=True)
    stationnement = models.ForeignKey(Stationnement, on_delete=models.CASCADE, related_name='reservations', null=True)
    price_per_hour = models.DecimalField(max_digits=5, decimal_places=2, default=0.0)

    def __str__(self):
        return f"Reservation at {self.station_name} (Bike ID: {self.bike_id}) - {self.velib.name} - {self.stationnement.location}"
