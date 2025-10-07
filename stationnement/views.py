from django.shortcuts import render
from rest_framework import generics
from .models import Stationnement
from .serializers import StationnementSerializer

class StationnementListCreateView(generics.ListCreateAPIView):
    queryset = Stationnement.objects.all()
    serializer_class = StationnementSerializer

class StationnementDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Stationnement.objects.all()
    serializer_class = StationnementSerializer
