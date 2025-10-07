from django.db import models
from stationnement.models import Stationnement

class Velib(models.Model):
    serial_number = models.CharField(max_length=50, editable=True)
    is_electric = models.BooleanField("Électrique", default=False)
    is_mecanic = models.BooleanField("Mécanique", default=False)
    stationnement = models.ForeignKey(Stationnement, on_delete=models.CASCADE, related_name='velibs', null=True)
    is_reserved = models.BooleanField(default=False)

    def save(self, *args, **kwargs):
        if not self.serial_number:
            self.serial_number = self.generate_serial_number()

        if self.is_electric:
            self.type = "Électrique"
        elif self.is_mecanic:
            self.type = "Mécanique"

        super().save(*args, **kwargs)

    @staticmethod
    def generate_serial_number():
        last_velib = Velib.objects.order_by('id').last()
        if last_velib:
            next_id = last_velib.id + 1
        else:
            next_id = 1
        return f"{next_id:05d}"

    def __str__(self):
        return self.serial_number