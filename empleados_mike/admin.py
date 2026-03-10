from django.contrib import admin
from .models import Departamento, Empleado, Producto, Cliente, Venta, DetalleVenta

@admin.register(Departamento)
class DepartamentoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'descripcion')
    search_fields = ('nombre',)

@admin.register(Empleado)
class EmpleadoAdmin(admin.ModelAdmin):
    list_display = ('user', 'puesto', 'departamento', 'fecha_inicio')
    list_filter = ('departamento', 'fecha_inicio')
    search_fields = ('user__username', 'puesto')
    list_select_related = ('user', 'departamento')
    raw_id_fields = ('user',)

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'marca', 'precio', 'stock', 'categoria')
    list_filter = ('categoria', 'marca')
    search_fields = ('nombre', 'marca')
    list_editable = ('precio', 'stock')

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'telefono')
    search_fields = ('nombre', 'telefono')

class DetalleVentaInline(admin.TabularInline):
    model = DetalleVenta
    extra = 1
    raw_id_fields = ('producto',)

@admin.register(Venta)
class VentaAdmin(admin.ModelAdmin):
    list_display = ('id', 'cliente', 'total', 'fecha')
    list_filter = ('fecha',)
    search_fields = ('cliente__nombre',)
    list_select_related = ('cliente',)
    readonly_fields = ('fecha',)
    inlines = [DetalleVentaInline]

@admin.register(DetalleVenta)
class DetalleVentaAdmin(admin.ModelAdmin):
    list_display = ('venta', 'producto', 'cantidad', 'subtotal')
    list_select_related = ('venta', 'producto')
    raw_id_fields = ('venta', 'producto')