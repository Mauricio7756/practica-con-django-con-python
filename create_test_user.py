#!/usr/bin/env python
"""Script para crear usuario de prueba"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core_main_inventario.settings')
django.setup()

from django.contrib.auth.models import User

# Crear usuario de prueba
user, created = User.objects.get_or_create(
    username='tester',
    defaults={
        'email': 'tester@example.com',
        'is_staff': False,
    }
)

if created:
    user.set_password('ClaveSegura123')
    user.save()
    print("✓ Usuario 'tester' creado exitosamente")
    print("  Usuario: tester")
    print("  Contraseña: ClaveSegura123")
else:
    print("✓ Usuario 'tester' ya existe, actualizando contraseña...")
    user.set_password('ClaveSegura123')
    user.save()
    print("  Contraseña actualizada a: ClaveSegura123")

print("\n✓ Ahora puedes iniciar sesión con:")
print("  Usuario: tester")
print("  Contraseña: ClaveSegura123")
