from django.shortcuts import render, redirect
from django.conf import settings
from django.core.mail import send_mail
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView, DeleteView, ListView, DetailView
from django.http import HttpResponseRedirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils.translation import gettext as _
from .models import *
from .Formularios.auth_forms import RegistroUsuarioForm, TestEmailForm
from .Formularios.empleado_forms import DepartamentoForm, EmpleadoForm, ProductoForm

def index(request):
    """Vista de inicio que redirige según el estado de autenticación"""
    if request.user.is_authenticated:
        return redirect('home')
    else:
        return redirect('login')

@login_required
def home(request):
    contexto = {
        'mensaje': _('Bienvenido al sistema de gestión de la Tienda de PC'),
        'user': request.user,
        'productos_count': Producto.objects.count(),
        'empleados_count': Empleado.objects.count(),
        'ventas_count': Venta.objects.count(),
    }
    return render(request, 'index.html', contexto)

def logout_view(request):
    logout(request)
    messages.success(request, 'Has cerrado sesión exitosamente.')
    return redirect('login')

def registro_usuario(request):
    if request.method == 'POST':
        form = RegistroUsuarioForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=password)
            login(request, user)
            messages.success(request, f'Cuenta creada exitosamente. ¡Bienvenido {username}!')
            return redirect('home')
    else:
        form = RegistroUsuarioForm()
    return render(request, 'registro.html', {'form': form})


@login_required
def test_email_tool(request):
    if not request.user.is_staff:
        messages.error(request, _('No tienes permisos para usar esta herramienta.'))
        return redirect('home')

    initial_data = {}
    if request.user.email:
        initial_data['destinatario'] = request.user.email

    if request.method == 'POST':
        form = TestEmailForm(request.POST)
        if form.is_valid():
            send_mail(
                subject=form.cleaned_data['asunto'],
                message=form.cleaned_data['mensaje'],
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[form.cleaned_data['destinatario']],
                fail_silently=False,
            )
            messages.success(request, _('Correo de prueba enviado correctamente.'))
            return redirect('test_email')
    else:
        form = TestEmailForm(initial=initial_data)

    return render(request, 'Herramientas/test_email.html', {'form': form})

class CreateViewDepartamento(LoginRequiredMixin, CreateView):
    model = Departamento
    form_class = DepartamentoForm
    template_name = 'Departamento/crear_departamento.html'
    success_url = reverse_lazy('home')

class ListViewEmpleado(LoginRequiredMixin, ListView):
    model = Empleado
    template_name = 'Empleado/listar_empleado.html'
    context_object_name = 'empleados'
    
    def get_queryset(self):
        return Empleado.objects.select_related('user', 'departamento').all()

class CreateViewEmpleado(LoginRequiredMixin, CreateView):
    model = Empleado
    form_class = EmpleadoForm
    template_name = 'Empleado/crear_empleado.html'
    success_url = reverse_lazy('listar_empleados')

    def get_initial(self):
        initial = super().get_initial()
        nuevo_user = self.request.GET.get('nuevo_user')
        nuevo_departamento = self.request.GET.get('nuevo_departamento')
        if nuevo_user:
            initial['user'] = nuevo_user
        if nuevo_departamento:
            initial['departamento'] = nuevo_departamento
        return initial

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.setdefault('user_form', UserCreationForm(prefix='user'))
        context.setdefault('departamento_form', DepartamentoForm(prefix='depto'))
        return context

    def post(self, request, *args, **kwargs):
        action = request.POST.get('action')
        if action == 'crear_usuario':
            user_form = UserCreationForm(request.POST, prefix='user')
            departamento_form = DepartamentoForm(prefix='depto')
            form = self.get_form()
            if user_form.is_valid():
                user = user_form.save()
                messages.success(request, f'Usuario {user.username} creado correctamente.')
                return HttpResponseRedirect(f"{self.request.path}?nuevo_user={user.id}")
            return self.render_to_response(self.get_context_data(form=form, user_form=user_form, departamento_form=departamento_form))

        if action == 'crear_departamento':
            departamento_form = DepartamentoForm(request.POST, prefix='depto')
            user_form = UserCreationForm(prefix='user')
            form = self.get_form()
            if departamento_form.is_valid():
                departamento = departamento_form.save()
                messages.success(request, f'Departamento {departamento.nombre} creado correctamente.')
                return HttpResponseRedirect(f"{self.request.path}?nuevo_departamento={departamento.id}")
            return self.render_to_response(self.get_context_data(form=form, user_form=user_form, departamento_form=departamento_form))

        return super().post(request, *args, **kwargs)

class UpdateViewEmpleado(LoginRequiredMixin, UpdateView):
    model = Empleado
    form_class = EmpleadoForm
    template_name = 'Empleado/editar_empleado.html'
    success_url = reverse_lazy('listar_empleados')

    def get_initial(self):
        initial = super().get_initial()
        nuevo_user = self.request.GET.get('nuevo_user')
        nuevo_departamento = self.request.GET.get('nuevo_departamento')
        if nuevo_user:
            initial['user'] = nuevo_user
        if nuevo_departamento:
            initial['departamento'] = nuevo_departamento
        return initial

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.setdefault('user_form', UserCreationForm(prefix='user'))
        context.setdefault('departamento_form', DepartamentoForm(prefix='depto'))
        return context

    def post(self, request, *args, **kwargs):
        action = request.POST.get('action')
        if action == 'crear_usuario':
            self.object = self.get_object()
            user_form = UserCreationForm(request.POST, prefix='user')
            departamento_form = DepartamentoForm(prefix='depto')
            form = self.get_form()
            if user_form.is_valid():
                user = user_form.save()
                messages.success(request, f'Usuario {user.username} creado correctamente.')
                return HttpResponseRedirect(f"{self.request.path}?nuevo_user={user.id}")
            return self.render_to_response(self.get_context_data(form=form, user_form=user_form, departamento_form=departamento_form))

        if action == 'crear_departamento':
            self.object = self.get_object()
            departamento_form = DepartamentoForm(request.POST, prefix='depto')
            user_form = UserCreationForm(prefix='user')
            form = self.get_form()
            if departamento_form.is_valid():
                departamento = departamento_form.save()
                messages.success(request, f'Departamento {departamento.nombre} creado correctamente.')
                return HttpResponseRedirect(f"{self.request.path}?nuevo_departamento={departamento.id}")
            return self.render_to_response(self.get_context_data(form=form, user_form=user_form, departamento_form=departamento_form))

        return super().post(request, *args, **kwargs)

class DeleteViewEmpleado(LoginRequiredMixin, DeleteView):
    model = Empleado
    template_name = 'Empleado/eliminar_empleado.html'
    success_url = reverse_lazy('listar_empleados')

class ListViewProducto(LoginRequiredMixin, ListView):
    model = Producto
    template_name = 'Producto/listar_producto.html'
    context_object_name = 'productos'

class CreateViewProducto(LoginRequiredMixin, CreateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'Producto/crear_producto.html'
    success_url = reverse_lazy('listar_productos')

class UpdateViewProducto(LoginRequiredMixin, UpdateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'Producto/editar_producto.html'
    success_url = reverse_lazy('listar_productos')

class DeleteViewProducto(LoginRequiredMixin, DeleteView):
    model = Producto
    template_name = 'Producto/eliminar_producto.html'
    success_url = reverse_lazy('listar_productos')

class ListViewVenta(LoginRequiredMixin, ListView):
    model = Venta
    template_name = 'Venta/listar_ventas.html'
    context_object_name = 'ventas'
    ordering = ['-fecha']
    
    def get_queryset(self):
        return Venta.objects.select_related('cliente').all()
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        ventas = self.get_queryset()
        from django.db.models import Sum, Avg, Count
        stats = ventas.aggregate(
            total_ingresos=Sum('total'),
            promedio_venta=Avg('total'),
            total_ventas=Count('id')
        )
        context['total_ingresos'] = stats['total_ingresos'] or 0
        context['promedio_venta'] = stats['promedio_venta'] or 0
        return context

class DetailViewVenta(LoginRequiredMixin, DetailView):
    model = Venta
    template_name = 'Venta/detalle_venta.html'
    context_object_name = 'venta'
    
    def get_queryset(self):
        return Venta.objects.select_related('cliente').prefetch_related(
            'detalles__producto'
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['detalles'] = self.object.detalles.select_related('producto').all()
        return context