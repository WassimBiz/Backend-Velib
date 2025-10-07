from django.urls import path
from .views import VelibListCreateView, VelibDetailView

urlpatterns = [
    path('', VelibListCreateView.as_view(), name='velib_list_create'),
    path('<int:pk>/', VelibDetailView.as_view(), name='velib_detail'),
]
