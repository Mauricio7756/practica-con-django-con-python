from django.urls import path
from django.contrib.auth import views as auth_views
from .views import *

urlpatterns = [
     path('', index, name='index'),
     path('home/', home, name='home'),
     path('herramientas/email-prueba/', test_email_tool, name='test_email'),

     path('departamento/crear/', CreateViewDepartamento.as_view(), name='crear_departamento'),

     path('empleado/listar/', ListViewEmpleado.as_view(), name='listar_empleados'),
     path('empleado/crear/', CreateViewEmpleado.as_view(), name='crear_empleado'),
     path('empleado/editar/<int:pk>/', UpdateViewEmpleado.as_view(), name='editar_empleado'),
     path('empleado/eliminar/<int:pk>/', DeleteViewEmpleado.as_view(), name='eliminar_empleado'),

     path('producto/listar/', ListViewProducto.as_view(), name='listar_productos'),
     path('producto/crear/', CreateViewProducto.as_view(), name='crear_producto'),
     path('producto/editar/<int:pk>/', UpdateViewProducto.as_view(), name='editar_producto'),
     path('producto/eliminar/<int:pk>/', DeleteViewProducto.as_view(), name='eliminar_producto'),

     path('venta/listar/', ListViewVenta.as_view(), name='listar_ventas'),
     path('venta/detalle/<int:pk>/', DetailViewVenta.as_view(), name='detalle_venta'),

     path('perfil/', perfil_usuario, name='perfil'),
     path('perfil/editar/', editar_perfil, name='editar_perfil'),

     path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
     path('logout/', logout_view, name='logout'),
     path('registro/', registro_usuario, name='registro'),

     path('password-reset/',
            auth_views.PasswordResetView.as_view(
                 template_name='password/password_reset.html',
                 email_template_name='password/password_reset_email.txt',
                 subject_template_name='password/password_reset_subject.txt',
            ),
          name='password_reset'),
     path('password-reset/done/',
          auth_views.PasswordResetDoneView.as_view(template_name='password/password_reset_done.html'),
          name='password_reset_done'),
     path('password-reset-confirm/<uidb64>/<token>/',
          auth_views.PasswordResetConfirmView.as_view(template_name='password/password_reset_confirm.html'),
          name='password_reset_confirm'),
     path('password-reset-complete/',
          auth_views.PasswordResetCompleteView.as_view(template_name='password/password_reset_complete.html'),
          name='password_reset_complete'),
]