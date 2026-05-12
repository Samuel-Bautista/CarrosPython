from django.urls import path
from . import views

urlpatterns = [
    path('buscar', views.buscar, name="buscar"),
    path('detalles/<int:id>/', views.detalles, name="detalles"),
    path("cotizacion/", views.crear_cotizacion, name="crear_cotizacion"),
]