from django import forms
from django.conf import settings
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.db.models import Count, Q
from empleados_mike.models import Departamento, Empleado, Producto, Venta


class EmpleadoForm(forms.ModelForm):
    class Meta:
        model = Empleado
        fields = ['user', 'puesto', 'departamento']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        clientes_con_compra = Venta.objects.values_list('cliente__nombre', flat=True).distinct()
        usuarios_compradores = User.objects.filter(username__in=clientes_con_compra)

        user_ids = usuarios_compradores.values_list('id', flat=True)
        selected_user_id = self.initial.get('user') or (self.instance.user_id if self.instance.pk else None)

        queryset = User.objects.filter(id__in=user_ids).order_by('username')
        if selected_user_id:
            queryset = User.objects.filter(Q(id__in=user_ids) | Q(id=selected_user_id)).order_by('username').distinct()
        if not queryset.exists():
            queryset = User.objects.order_by('username')

        compras_por_usuario = {
            item['cliente__nombre']: item['total']
            for item in Venta.objects.values('cliente__nombre').annotate(total=Count('id'))
        }

        self.fields['user'].queryset = queryset
        self.fields['user'].empty_label = '---------'
        self.fields['user'].label = 'User'
        self.fields['user'].label_from_instance = lambda obj: (
            f"{obj.username} ({compras_por_usuario.get(obj.username, 0)} compra(s))"
        )
        self.fields['user'].help_text = 'Se muestran usuarios que han comprado; también puedes crear uno abajo.'

        self.fields['puesto'].widget.attrs.update({'placeholder': 'CARGO_EMPLEADO...'})

class DepartamentoForm(forms.ModelForm):
    class Meta:
        model = Departamento
        fields = "__all__"
        labels = {
            'nombre': 'Nombre del Departamento',
            'descripcion': 'Descripción del Departamento',
        }
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['nombre', 'marca', 'precio', 'stock', 'categoria', 'imagen']
        labels = {
            'nombre': 'Nombre del Producto',
            'marca': 'Marca',
            'precio': 'Precio',
            'stock': 'Stock Disponible',
            'categoria': 'Categoría',
            'imagen': 'Imagen del Producto',
        }
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'marca': forms.TextInput(attrs={'class': 'form-control'}),
            'precio': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'stock': forms.NumberInput(attrs={'class': 'form-control'}),
            'categoria': forms.Select(attrs={'class': 'form-control'}),
            'imagen': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }

    def clean_imagen(self):
        imagen = self.cleaned_data.get('imagen')
        if imagen and imagen.size > settings.MAX_UPLOAD_SIZE:
            raise ValidationError('La imagen no puede superar los 50 MB.')
        return imagen