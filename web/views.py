from django.http import HttpResponse
from django.shortcuts import render
from vehiculos.models import Vehiculo


# Create your views here.
##@login_required
def index(request):
    vehiculos = Vehiculo.objects.filter(estado="disponible")[:4]

    return render(request, "web/index.html", {
        "vehiculos": vehiculos
    })

def contacto(request):
    return render(request, "web/contacto.html", {})

def nosotros(request):
    return render(request, "web/nosotros.html", {})

def login(request):
    return render(request, "web/login.html", {})