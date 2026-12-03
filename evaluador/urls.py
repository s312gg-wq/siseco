from django.urls import path
from .views import calcular_tir_view

urlpatterns = [
    path("", calcular_tir_view, name="calcular_tir"),
]