from rest_framework import serializers
from .models import Stationnement

class StationnementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Stationnement
        fields = ['id', 'name', 'address', 'latitude', 'longitude']
