from django.db import models

class Stationnement(models.Model):
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=200)
    latitude = models.FloatField(default=0.0) 
    longitude = models.FloatField(default=0.0)

    def __str__(self):
        return self.name
