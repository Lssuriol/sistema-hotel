from django.urls import path
from . import views

app_name = 'reservas'

urlpatterns = [
    path('', views.HabitacionListView.as_view(), name='habitacion_list'),
    path('habitacion/nueva/', views.HabitacionCreateView.as_view(), name='habitacion_create'),
    path('habitacion/editar/<int:pk>/', views.HabitacionUpdateView.as_view(), name='habitacion_update'),
    path('habitacion/eliminar/<int:pk>/', views.HabitacionDeleteView.as_view(), name='habitacion_delete'),

  
    path('estados/', views.EstadoListView.as_view(), name='estado_list'),
    path('estado/nuevo/', views.EstadoCreateView.as_view(), name='estado_create'),
    path('estado/editar/<int:pk>/', views.EstadoUpdateView.as_view(), name='estado_update'),
    path('estado/eliminar/<int:pk>/', views.EstadoDeleteView.as_view(), name='estado_delete'),
]