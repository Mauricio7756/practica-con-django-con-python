from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView, DeleteView, ListView
from .models import *
from .Formularios.empleado_forms import DepartamentoForm, ProductoForm

def home(request):
    contexto = {
        'mensaje': 'Bienvenido al sistema de gestión de la Tienda de PC',
        'user': request.user
    }
    return render(request, 'index.html', contexto)

# CRUD DEPARTAMENTO
class CreateViewDepartamento(CreateView):
    model = Departamento
    form_class = DepartamentoForm
    template_name = 'Departamento/crear_departamento.html'
    success_url = reverse_lazy('home')

# CRUD EMPLEADO
class ListViewEmpleado(ListView):
    model = Empleado
    template_name = 'Empleado/listar_empleado.html'
    context_object_name = 'empleados'

class CreateViewEmpleado(CreateView):
    model = Empleado
    fields = ['user', 'puesto', 'departamento']
    template_name = 'Empleado/crear_empleado.html'
    success_url = reverse_lazy('listar_empleados')

# CRUD PRODUCTO
class ListViewProducto(ListView):
    model = Producto
    template_name = 'Producto/listar_producto.html'
    context_object_name = 'productos'

class CreateViewProducto(CreateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'Producto/crear_producto.html'
    success_url = reverse_lazy('listar_productos')

class UpdateViewProducto(UpdateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'Producto/editar_producto.html'
    success_url = reverse_lazy('listar_productos')

class DeleteViewProducto(DeleteView):
    model = Producto
    template_name = 'Producto/eliminar_producto.html'
    success_url = reverse_lazy('listar_productos')