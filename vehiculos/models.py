from django.db import models
from django.contrib.auth.models import User


# =========================
# CLIENTE
# =========================
class Cliente(models.Model):
    nombre_1 = models.CharField(max_length=100)
    nombre_2 = models.CharField(max_length=100, null=True, blank=True)
    apellido_1 = models.CharField(max_length=100)
    apellido_2 = models.CharField(max_length=100, null=True, blank=True)
    correo = models.CharField(max_length=150)
    telefono = models.CharField(max_length=10)
    cedula = models.CharField(max_length=10, null=True, blank=True)

    def __str__(self):
        return f"{self.nombre_1} {self.apellido_1}"


# =========================
# VEHICULO
# =========================
class Vehiculo(models.Model):
    marca = models.CharField(max_length=100)
    modelo = models.CharField(max_length=100)
    color = models.CharField(max_length=50)
    vin = models.CharField(max_length=100, unique=True)
    placa = models.CharField(max_length=20, unique=True)
    anio = models.IntegerField()
    tipo = models.CharField(max_length=10)
    estado = models.CharField(max_length=15)
    kilometraje = models.IntegerField(null=True, blank=True)
    combustible = models.CharField(max_length=20, null=True, blank=True)
    transmision = models.CharField(max_length=20, null=True, blank=True)
    stock = models.BooleanField(default=True)
    motor = models.CharField(max_length=50, null=True, blank=True)
    traccion = models.CharField(max_length=20, null=True, blank=True)
    precio = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)

    propietario = models.ForeignKey(
        Cliente,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    def __str__(self):
        return f"{self.marca} {self.modelo}"


# =========================
# FOTOS VEHICULO (1 a muchos)
# =========================
class VehiculoFoto(models.Model):
    vehiculo = models.ForeignKey(
        Vehiculo,
        on_delete=models.CASCADE,
        related_name="fotos"
    )

    imagen_url = models.CharField(max_length=255)

    def __str__(self):
        return f"Foto de {self.vehiculo.marca}"


# =========================
# VENTA
# =========================
class Venta(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)

    forma_pago = models.CharField(max_length=20)
    banco = models.CharField(max_length=100, blank=True, null=True)
    fecha_venta = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Venta #{self.id}"


class VentaVehiculo(models.Model):
    venta = models.ForeignKey(Venta, on_delete=models.CASCADE)
    vehiculo = models.ForeignKey(Vehiculo, on_delete=models.CASCADE, null=True, blank=True)
    precio = models.DecimalField(max_digits=12, decimal_places=2)

    class Meta:
        unique_together = ('venta', 'vehiculo')


# =========================
# COTIZACION
# =========================
class Cotizacion(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)

    vehiculo = models.ForeignKey(Vehiculo, on_delete=models.CASCADE)

    estado = models.CharField(max_length=20, default="pendiente")
    comentario = models.TextField(blank=True, null=True)
    fecha_solicitud = models.DateTimeField(auto_now_add=True)

# =========================
# CITA
# =========================
class Cita(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    usuario = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    fecha_hora = models.DateTimeField()
    estado = models.CharField(max_length=20, default="solicitada")


# =========================
# ALERTA DOCUMENTOS
# =========================
class AlertaDocumento(models.Model):
    vehiculo = models.ForeignKey(Vehiculo, on_delete=models.CASCADE)

    tipo_documento = models.CharField(max_length=20)
    fecha_vencimiento = models.DateField()
    estado = models.CharField(max_length=20, default="vigente")