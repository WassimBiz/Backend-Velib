from django.test import TestCase
from .models import Reservation, Stationnement

class ReservationModelTest(TestCase):
    def setUp(self):
        self.stationnement = Stationnement.objects.create(location="Test Location", latitude=48.8566, longitude=2.3522)
        self.reservation = Reservation.objects.create(
            station_name="Test Station",
            bike_id=1,
            reservation_date="2024-05-29",
            is_cancelled=False,
            availability=True,
            electric_bikes=5,
            non_electric_bikes=10,
            velib=1,
            stationnement=self.stationnement.id
        )

    def test_reservation_creation(self):
        self.assertEqual(self.reservation.station_name, 'Test Station')
        self.assertEqual(self.reservation.bike_id, 1)
        self.assertEqual(self.reservation.electric_bikes, 5)
        self.assertEqual(self.reservation.non_electric_bikes, 10)

class StationnementModelTest(TestCase):
    def setUp(self):
        self.stationnement = Stationnement.objects.create(location="Test Location", latitude=48.8566, longitude=2.3522)

    def test_stationnement_creation(self):
        self.assertEqual(self.stationnement.location, 'Test Location')
        self.assertEqual(self.stationnement.latitude, 48.8566)
        self.assertEqual(self.stationnement.longitude, 2.3522)
 