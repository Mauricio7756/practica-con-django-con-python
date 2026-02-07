from django.contrib import admin
from .models import Departamento, Empleado, Producto, Cliente, Venta, DetalleVenta

admin.site.register(Departamento)
admin.site.register(Empleado)
admin.site.register(Producto)
admin.site.register(Cliente)
admin.site.register(Venta)
admin.site.register(DetalleVenta)