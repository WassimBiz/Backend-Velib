# get_velib/views.py
from django.http import JsonResponse
from .models import Velib

def get_velib(request):
    velibs = Velib.objects.all().values()
    return JsonResponse(list(velibs), safe=False)
