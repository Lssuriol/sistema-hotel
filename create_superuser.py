import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.models import User

# Crear superusuario si no existe
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser(
        username='admin',
        email='admin@hotel.com',
        password='admin123'
    )
    print("✅ Superusuario creado: admin / admin123")
else:
    print("ℹ️ El usuario 'admin' ya existe")