from django.urls import path
from .views import calcular_tir_view, teoria_view

urlpatterns = [
    path("", calcular_tir_view, name="inicio"),
    path("calcular/", calcular_tir_view, name="calcular_tir"),
    path("teoria/", teoria_view, name="teoria"),
    #path("usar-ia/", usar_ia_view, name="usar_ia"),
]