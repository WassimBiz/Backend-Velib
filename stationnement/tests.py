from django.test import TestCase
from .models import Stationnement

class StationnementModelTest(TestCase):
    def setUp(self):
        self.stationnement = Stationnement.objects.create(
            
        )

    def test_stationnement_creation(self):
        self.assertEqual(self.stationnement.some_field, 'expected_value')