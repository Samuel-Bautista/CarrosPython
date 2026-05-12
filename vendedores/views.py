from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from vehiculos.models import Cotizacion, Cliente, Vehiculo, VehiculoFoto, Venta, VentaVehiculo
from django.utils import timezone
import json
from datetime import datetime
from django.http import JsonResponse

# Create your views here.
@login_required
def dashboard(request):
    hoy = datetime.now()

    venta = Venta.objects.filter(
        usuario_id=request.user,
        fecha_venta__year=hoy.year,
        fecha_venta__month=hoy.month
    )
    total_unidades = venta.count()

    cotizaciones = Cotizacion.objects.filter(estado="pendiente")
    total = cotizaciones.count()
    cotizaciones = cotizaciones[:5]

    for c in cotizaciones:
        foto = VehiculoFoto.objects.filter(
            vehiculo_id=c.vehiculo_id
        ).first()

        c.foto_url = foto.imagen_url

    return render(request, "vendedores/dashboard.html", {
        "cotizaciones": cotizaciones,
        "total": total,
        "total_unidades": total_unidades
    })

@login_required
def solicitudes(request):
    cotizaciones = Cotizacion.objects.filter(estado="pendiente")[:10]

    return render(request, "vendedores/solicitudes.html", {
        "cotizaciones": cotizaciones
    })

@login_required
def venta(request):
    cotizaciones = Cotizacion.objects.filter(estado="pendiente")[:10]

    return render(request, "vendedores/venta.html", {
        "cotizaciones": cotizaciones
    })

@login_required
def registrar_vehiculo(request):

    if request.method == "POST":

        marca = request.POST.get("marca", "").strip()
        modelo = request.POST.get("modelo", "").strip()
        color = request.POST.get("color", "").strip()
        vin = request.POST.get("vin", "").strip()
        placa = request.POST.get("placa", "").strip().upper()
        anio = request.POST.get("anio", "").strip()
        tipo = request.POST.get("tipo", "").strip()
        kilometraje = request.POST.get("kilometraje", "").strip()
        combustible = request.POST.get("combustible", "").strip()
        transmision = request.POST.get("transmision", "").strip()
        motor = request.POST.get("motor", "").strip()
        traccion = request.POST.get("traccion", "").strip()
        precio = request.POST.get("precio", "").strip()
        imagenes = request.POST.getlist("imagenes[]")

        imagenes_validas = [img.strip() for img in imagenes if img.strip()]

        errores = False

        if not marca:
            messages.error(request, "La marca es obligatoria")
            errores = True

        if not modelo:
            messages.error(request, "El modelo es obligatorio")
            errores = True

        if not color:
            messages.error(request, "El color es obligatorio")
            errores = True

        if not vin:
            messages.error(request, "El VIN es obligatorio")
            errores = True

        if not placa:
            messages.error(request, "La placa es obligatoria")
            errores = True

        if not anio:
            messages.error(request, "El año es obligatorio")
            errores = True

        if not tipo:
            messages.error(request, "El tipo es obligatorio")
            errores = True

        if not kilometraje:
            messages.error(request, "El kilometraje es obligatorio")
            errores = True

        if not combustible:
            messages.error(request, "El combustible es obligatorio")
            errores = True

        if not transmision:
            messages.error(request, "La transmisión es obligatoria")
            errores = True

        if not motor:
            messages.error(request, "El motor es obligatorio")
            errores = True

        if not traccion:
            messages.error(request, "La tracción es obligatoria")
            errores = True

        if not precio:
            messages.error(request, "El precio es obligatorio")
            errores = True

        if vin and Vehiculo.objects.filter(vin=vin).exists():
            messages.error(request, "El VIN ya está registrado")
            errores = True

        if placa and Vehiculo.objects.filter(placa=placa).exists():
            messages.error(request, "La placa ya está registrada")
            errores = True

        if len(imagenes_validas) == 0:
            messages.error(request, "Debes agregar al menos una imagen")
            errores = True

        if errores:
            return render(request, "vendedores/registrarVehiculo.html", {
                "datos": request.POST,
                "imagenes": request.POST.getlist("imagenes[]")
            })

        vehiculo = Vehiculo.objects.create(
            marca=marca,
            modelo=modelo,
            color=color,
            vin=vin,
            placa=placa,
            anio=anio,
            tipo=tipo,
            estado="disponible",
            kilometraje=kilometraje,
            combustible=combustible,
            transmision=transmision,
            motor=motor,
            traccion=traccion,
            precio=precio
        )

        for img in imagenes:
            if img.strip():
                VehiculoFoto.objects.create(
                    vehiculo=vehiculo,
                    imagen_url=img.strip()
                )

        return redirect("dashboard")

    return render(request, "vendedores/registrarVehiculo.html")

@login_required
def responder_cotizacion(request, id):
    if request.method == "POST":
        cotizacion = Cotizacion.objects.get(id=id)
        cotizacion.estado = "respondido"
        cotizacion.save()

    return JsonResponse({"ok": True})

def buscar_clientes(request):
    print("ENTRO A BUSCAR CLIENTES")
    q = request.GET.get('q', '')

    cliente = Cliente.objects.filter(telefono__icontains=q)[:10]

    data = list(cliente.values(
        'nombre_1', 'apellido_1', 'correo', 'telefono'
    ))

    return JsonResponse(data, safe=False)

def buscar_vehiculos(request):
    q = request.GET.get('q', '')

    vehiculos = Vehiculo.objects.filter(estado='disponible')

    if q:
        vehiculos = vehiculos.filter(placa__icontains=q)

    data = []

    for v in vehiculos:
        foto = VehiculoFoto.objects.filter(vehiculo=v).first()

        data.append({
            "id": v.id,
            "marca": v.marca,
            "modelo": v.modelo,
            "anio": v.anio,
            "color": v.color,
            "placa": v.placa,
            "imagen": foto.imagen_url if foto and foto.imagen_url else ""
        })

    return JsonResponse(data, safe=False)

def crear_venta(request):
    if request.method == "POST":

        data = json.loads(request.body)

        cliente, created = Cliente.objects.get_or_create(
            telefono=data.get("telefono"),
            defaults={
                "nombre_1": data.get("nombre_1"),
                "nombre_2": data.get("nombre_2"),
                "apellido_1": data.get("apellido_1"),
                "apellido_2": data.get("apellido_2"),
                "cedula": data.get("cedula"),
                "correo": data.get("correo"),
                "precio": data.get("precio"),
            }
        )

        if not data.get("precio"):
            return JsonResponse({"error": "Precio obligatorio"}, status=400)

        if not created:
            if not cliente.cedula:
                cliente.cedula = data.get("cedula")
            if not cliente.apellido_2:
                cliente.apellido_2 = data.get("apellido_2")
            cliente.save()

        vehiculo = Vehiculo.objects.get(id=data.get("vehiculo_id"))

        if vehiculo.estado == "vendido":
            return JsonResponse({"error": "Vehículo ya vendido"}, status=400)

        vehiculo.estado = "vendido"
        vehiculo.save()

        venta = Venta.objects.create(
            cliente=cliente,
            usuario_id=request.user.id,
            forma_pago="efectivo",
            banco=data.get("banco"),
        )

        VentaVehiculo.objects.create(
            venta=venta,
            vehiculo=vehiculo,
            precio=data.get("precio")
        )

        return JsonResponse({
            "ok": True,
            "venta_id": venta.id
        })