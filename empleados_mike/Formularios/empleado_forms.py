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
        widgets = {
            'user': forms.Select(attrs={'class': 'form-control'}),
        }

    user = forms.ModelChoiceField(queryset=User.objects.none(), required=False, empty_label="--- Selecciona o crea un usuario ---")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Prioridad 1: Si instance existe, mantener su user
        if self.instance.pk:
            self.fields['user'].queryset = User.objects.filter(id=self.instance.user_id)
            return

        # Prioridad 2: Users con compras (recomendados)
        clientes_con_compra = Venta.objects.values_list('cliente__nombre', flat=True).distinct()
        usuarios_compradores = User.objects.filter(username__in=clientes_con_compra)
        
        if usuarios_compradores.exists():
            self.fields['user'].queryset = usuarios_compradores.order_by('username')
        else:
            """Prioridad 3: TODOS los users si no hay compradores"""
            self.fields['user'].queryset = User.objects.all().order_by('username')

        self.fields['user'].label = 'Usuario'
        self.fields['user'].help_text = 'Crea un usuario arriba si no ves el deseado. Users con compras recomendados.'

        self.fields['puesto'].widget.attrs.update({'placeholder': 'Ej: Desarrollador, Gerente...'})
        self.fields['departamento'].empty_label = "--- Selecciona o crea departamento ---"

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