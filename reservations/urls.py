from django.urls import path
from .views import ReservationListCreateView, ReservationDetailView, reservation_success

urlpatterns = [
    path('', ReservationListCreateView.as_view(), name='reservation_list'),
    path('<int:pk>/', ReservationDetailView.as_view(), name='reservation_detail'),
    path('success/', reservation_success, name='reservation_success'),
]