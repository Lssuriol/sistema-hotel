from django.db import models

# Create your models here.

class Estado(models.Model):
    """
    Tabla: estados
    Representa el estado de una habitación (Disponible, Ocupada, etc.)
    """
    id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=50, unique=True, help_text="Nombre del estado (ej: Disponible, Ocupada)")
    descripcion = models.TextField(blank=True, null=True, help_text="Descripción opcional del estado")
    fecha_creacion = models.DateTimeField(auto_now_add=True, help_text="Fecha de registro del estado")
    activo = models.BooleanField(default=True, help_text="¿Está activo este estado?")

    class Meta:
        verbose_name = "Estado"
        verbose_name_plural = "Estados"
        ordering = ['nombre']

    def __str__(self):
        return self.nombre


class Habitacion(models.Model):
    """
    Tabla: habitaciones
    Representa una habitación del hotel
    """
    id = models.AutoField(primary_key=True)
    numero = models.CharField(max_length=10, unique=True, help_text="Número de habitación (ej: 101, 205-A)")
    tipo = models.CharField(max_length=50, choices=[
        ('simple', 'Simple'),
        ('doble', 'Doble'),
        ('suite', 'Suite'),
        ('presidencial', 'Presidencial')
    ], help_text="Tipo de habitación")
    precio = models.DecimalField(max_digits=10, decimal_places=2, help_text="Precio por noche")
    imagen = models.ImageField(upload_to='habitaciones/', blank=True, null=True, help_text="Imagen de la habitación")
    estado = models.ForeignKey(Estado, on_delete=models.CASCADE, related_name='habitaciones', help_text="Estado actual de la habitación")
    descripcion = models.TextField(blank=True, null=True, help_text="Descripción detallada de la habitación")
    fecha_registro = models.DateTimeField(auto_now_add=True, help_text="Fecha de registro de la habitación")

    class Meta:
        verbose_name = "Habitación"
        verbose_name_plural = "Habitaciones"
        ordering = ['numero']

    def __str__(self):
        return f"Habitación {self.numero} - {self.tipo}"