from django.shortcuts import render
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Estado, Habitacion

# ==========================
# VISTAS PARA LA TABLA ESTADOS
# ==========================

# 1. Listar estados
class EstadoListView(ListView):
    model = Estado
    template_name = 'reservas/estado_list.html'
    context_object_name = 'estados'

# 2. Crear estado
class EstadoCreateView(CreateView):
    model = Estado
    template_name = 'reservas/estado_form.html'
    fields = ['nombre', 'descripcion']
    success_url = reverse_lazy('reservas:estado_list')  

# 3. Editar estado
class EstadoUpdateView(UpdateView):
    model = Estado
    template_name = 'reservas/estado_form.html'
    fields = ['nombre', 'descripcion']
    success_url = reverse_lazy('reservas:estado_list')  

# 4. Eliminar estado
class EstadoDeleteView(DeleteView):
    model = Estado
    template_name = 'reservas/estado_confirm_delete.html'
    success_url = reverse_lazy('reservas:estado_list')  


# ==========================
# VISTAS PARA LA TABLA HABITACIONES
# ==========================

# 1. Listar habitaciones
class HabitacionListView(ListView):
    model = Habitacion
    template_name = 'reservas/habitacion_list.html'
    context_object_name = 'habitaciones'

# 2. Crear habitación
class HabitacionCreateView(CreateView):
    model = Habitacion
    template_name = 'reservas/habitacion_form.html'
    fields = ['numero', 'tipo', 'precio', 'imagen', 'estado', 'descripcion']
    success_url = reverse_lazy('reservas:habitacion_list')  

# 3. Editar habitación
class HabitacionUpdateView(UpdateView):
    model = Habitacion
    template_name = 'reservas/habitacion_form.html'
    fields = ['numero', 'tipo', 'precio', 'imagen', 'estado', 'descripcion']
    success_url = reverse_lazy('reservas:habitacion_list')  

# 4. Eliminar habitación
class HabitacionDeleteView(DeleteView):
    model = Habitacion
    template_name = 'reservas/habitacion_confirm_delete.html'
    success_url = reverse_lazy('reservas:habitacion_list')  