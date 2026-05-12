from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404

from .models import Vehiculo, VehiculoFoto, Cotizacion, Cliente


# Create your views here.
def buscar(request):
    vehiculos = Vehiculo.objects.filter(estado="disponible")

    tipos = request.GET.getlist('tipo')
    anio = request.GET.get('anio')
    precio_max = request.GET.get('precio_max')

    if tipos:
        vehiculos = vehiculos.filter(tipo__in=tipos)

    if anio:
        vehiculos = vehiculos.filter(anio=anio)

    if precio_max:
        vehiculos = vehiculos.filter(precio__lte=precio_max)

    return render(request, "vehiculos/buscar.html", {
        "vehiculos": vehiculos,
        "tipos": tipos,
        "anio": anio,
        "precio_max": precio_max,
    })

def detalles(request, id):
    vehiculo = get_object_or_404(Vehiculo, id=id)
    vehiculo_foto = vehiculo.fotos.all()[:6]

    return render(request, "vehiculos/detalles.html", {
        'v': vehiculo,
        'vehiculo_foto': vehiculo_foto
    })

def crear_cotizacion(request):
    if request.method == "POST":

        vehiculo = Vehiculo.objects.get(id=request.POST["id"])
        
        cliente, created = Cliente.objects.get_or_create(
            telefono=request.POST.get("telefono"),
            defaults={
                "nombre_1": request.POST["nombre"],
                "apellido_1": request.POST.get("apellido"),
                "correo": request.POST.get("correo"),
            }
        )

        Cotizacion.objects.create(
            cliente=cliente,
            vehiculo=vehiculo,
            comentario=request.POST.get("mensaje")
        )

        return redirect("/")

    return redirect("/")