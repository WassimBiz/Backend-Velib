from rest_framework import serializers
from.models import Velib

class VelibSerializer(serializers.ModelSerializer):
    class Meta:
        model = Velib
        fields = '__all__'