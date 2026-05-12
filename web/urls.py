from django.urls import path, include
from . import views
from django.contrib import admin

urlpatterns = [
    path('', views.index, name="index"),
    path('contacto', views.contacto, name="contacto"),
    path('nosotros', views.nosotros, name="nosotros"),
    path('accounts/', include('django.contrib.auth.urls')),
]