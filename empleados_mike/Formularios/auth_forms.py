from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _
from empleados_mike.models import Perfil


class RegistroUsuarioForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        label=_("Correo electrónico"),
        widget=forms.EmailInput(attrs={"autocomplete": "email"}),
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email", "password1", "password2")

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(_("Ya existe una cuenta con este correo electrónico."))
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
        return user


class TestEmailForm(forms.Form):
    destinatario = forms.EmailField(required=True, label=_("Correo destino"))
    asunto = forms.CharField(required=True, max_length=150, label=_("Asunto"))
    mensaje = forms.CharField(required=True, widget=forms.Textarea, label=_("Mensaje"))


class PerfilUsuarioForm(forms.ModelForm):
    """Formulario para editar información del perfil del usuario"""
    first_name = forms.CharField(
        max_length=30, 
        required=False, 
        label=_("Nombre"),
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    last_name = forms.CharField(
        max_length=150, 
        required=False, 
        label=_("Apellido"),
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    email = forms.EmailField(
        required=True,
        label=_("Correo electrónico"),
        widget=forms.EmailInput(attrs={'class': 'form-control'})
    )

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()
        if User.objects.filter(email__iexact=email).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError(_("Ya existe una cuenta con este correo electrónico."))
        return email


class PerfilForm(forms.ModelForm):
    """Formulario para editar el perfil extendido"""
    
    class Meta:
        model = Perfil
        fields = ['foto_perfil', 'telefono', 'empresa', 'bio', 'ubicacion', 'sitio_web']
        labels = {
            'foto_perfil': _('Foto de Perfil'),
            'telefono': _('Teléfono'),
            'empresa': _('Empresa'),
            'bio': _('Biografía/Acerca de ti'),
            'ubicacion': _('Ubicación'),
            'sitio_web': _('Sitio Web'),
        }
        widgets = {
            'foto_perfil': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control', 'placeholder': _('Ej: +1-800-000-0000')}),
            'empresa': forms.TextInput(attrs={'class': 'form-control', 'placeholder': _('Tu empresa')}),
            'bio': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': _('Cuéntanos sobre ti')}),
            'ubicacion': forms.TextInput(attrs={'class': 'form-control', 'placeholder': _('Tu ciudad/país')}),
            'sitio_web': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://example.com'}),
        }