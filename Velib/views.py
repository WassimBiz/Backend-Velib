from django.shortcuts import render
from rest_framework import generics
from .models import Velib
from .serializers import VelibSerializer

class VelibListCreateView(generics.ListCreateAPIView):
    queryset = Velib.objects.all()
    serializer_class = VelibSerializer

class VelibDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Velib.objects.all()
    serializer_class = VelibSerializer
