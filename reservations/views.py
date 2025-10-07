from rest_framework import generics
from .models import Reservation
from .serializers import ReservationSerializer
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

class ReservationListCreateView(generics.ListCreateAPIView):
    queryset = Reservation.objects.all()
    serializer_class = ReservationSerializer

    def perform_create(self, serializer):
        serializer.save()

class ReservationDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Reservation.objects.all()
    serializer_class = ReservationSerializer

@csrf_exempt
def reservation_success(request):
    return JsonResponse({
        'message': "C'est tout bon ! Le Velib est maintenant en attente de votre part amusez-vous bien et faites attention sur la route !"
    })
