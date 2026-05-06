from django.contrib import admin
from .models import Estado, Habitacion

# Register your models here.

@admin.register(Estado)
class EstadoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'descripcion', 'fecha_creacion', 'activo')
    search_fields = ('nombre',)
    list_filter = ('activo',)
    ordering = ('nombre',)


@admin.register(Habitacion)
class HabitacionAdmin(admin.ModelAdmin):
    list_display = ('id', 'numero', 'tipo', 'precio', 'estado', 'fecha_registro')
    search_fields = ('numero', 'tipo')
    list_filter = ('tipo', 'estado')
    ordering = ('numero',)