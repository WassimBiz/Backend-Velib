from django.urls import path
from .views import get_velib

urlpatterns = [
    path('get_velib/', get_velib, name='get_velib'),
]