from django.test import TestCase
from .models import Velib

class VelibModelTest(TestCase):
    def setUp(self):
        self.velib = Velib.objects.create(
            
        )

    def test_velib_creation(self):
        self.assertEqual(self.velib.some_field, 'expected_value')