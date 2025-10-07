from django.urls import path
from.views import StationnementListCreateView, StationnementDetailView

urlpatterns = [
    path('', StationnementListCreateView.as_view(), name='list_stations'),

    path('<int:pk>/', StationnementDetailView.as_view(), name='station_details'),
]
