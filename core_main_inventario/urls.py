
from django.contrib import admin
from django.urls import path , include

urlpatterns = [
    path('admin/', admin.site.urls),
    # URL DE MI APP EMPLEADOS
    path('', include('empleados_mike.urls')),
]
