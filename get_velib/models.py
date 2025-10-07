from django.db import models

class Velib(models.Model):
    nom = models.CharField(max_length=100)
    adresse = models.CharField(max_length=255)

    class Meta:
        db_table = 'stationnement_velib'
