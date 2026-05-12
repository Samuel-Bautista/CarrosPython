from django.contrib import admin
from .models import (
    Cliente,
    Vehiculo,
    VehiculoFoto,
    Venta,
    VentaVehiculo,
    Cotizacion,
    Cita,
    AlertaDocumento
)

# =========================
# CLIENTE
# =========================
@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ("nombre_1", "apellido_1", "nombre_2", "apellido_2", "telefono", "correo")
    search_fields = ("nombre_1", "apellido_1", "cedula")


# =========================
# VEHICULO
# =========================
class VehiculoFotoInline(admin.TabularInline):
    model = VehiculoFoto
    extra = 1


@admin.register(Vehiculo)
class VehiculoAdmin(admin.ModelAdmin):
    list_display = ("marca", "modelo", "placa", "estado", "tipo")
    search_fields = ("marca", "modelo", "placa")
    list_filter = ("estado", "tipo")
    inlines = [VehiculoFotoInline]


# =========================
# VENTA
# =========================
@admin.register(Venta)
class VentaAdmin(admin.ModelAdmin):
    list_display = ("id", "cliente", "usuario", "forma_pago", "fecha_venta")
    search_fields = ("cliente__nombre_1", "cliente__apellido_1")


@admin.register(VentaVehiculo)
class VentaVehiculoAdmin(admin.ModelAdmin):
    list_display = ("venta", "vehiculo", "precio")


# =========================
# COTIZACION
# =========================
@admin.register(Cotizacion)
class CotizacionAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'cliente',
        'vehiculo',
        'estado',
        'fecha_solicitud'
    )


# =========================
# CITA
# =========================
@admin.register(Cita)
class CitaAdmin(admin.ModelAdmin):
    list_display = ("cliente", "usuario", "fecha_hora", "estado")


# =========================
# ALERTAS
# =========================
@admin.register(AlertaDocumento)
class AlertaDocumentoAdmin(admin.ModelAdmin):
    list_display = ("vehiculo", "tipo_documento", "fecha_vencimiento", "estado")