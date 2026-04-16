from django.urls import path
from . import views

urlpatterns = [
   path('artikel/', views.kelola_artikel),
]