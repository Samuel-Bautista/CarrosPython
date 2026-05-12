from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name="dashboard"),
    path('solicitudes', views.solicitudes, name="solicitudes"),
    path('venta', views.venta, name="venta"),
    path('buscar-clientes/', views.buscar_clientes, name='buscar_clientes'),
    path('buscar-vehiculos/', views.buscar_vehiculos, name='buscar_vehiculos'),
    path('crear-venta/', views.crear_venta, name='crear_venta'),
    path('registrarVehiculo', views.registrar_vehiculo, name='registrar_vehiculo'),
    path('cotizacion/<int:id>/responder/', views.responder_cotizacion, name='responder_cotizacion'),
]