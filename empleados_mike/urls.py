from django.urls import path
from django.contrib.auth import views as auth_views
from .views import *

urlpatterns = [
    path('home/', home, name='home'),
    
    # Departamento
    path('departamento/crear/', CreateViewDepartamento.as_view(), name='crear_departamento'),
    
    # Empleados
    path('empleado/listar/', ListViewEmpleado.as_view(), name='listar_empleados'),
    path('empleado/crear/', CreateViewEmpleado.as_view(), name='crear_empleado'),

    # Productos
    path('producto/listar/', ListViewProducto.as_view(), name='listar_productos'),
    path('producto/crear/', CreateViewProducto.as_view(), name='crear_producto'),
    path('producto/editar/<int:pk>/', UpdateViewProducto.as_view(), name='editar_producto'),
    path('producto/eliminar/<int:pk>/', DeleteViewProducto.as_view(), name='eliminar_producto'),
    
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]