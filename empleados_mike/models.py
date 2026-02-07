from django.db import models
from django.contrib.auth.models import User

class Departamento(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    def __str__(self): return self.nombre

class Empleado(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    puesto = models.CharField(max_length=100)
    departamento = models.ForeignKey(Departamento, on_delete=models.CASCADE)
    fecha_inicio = models.DateField(auto_now_add=True)
    def __str__(self): return f"{self.user.username} - {self.puesto}"

class Producto(models.Model):
    CATEGORIAS = [('CPU', 'Procesadores'), ('GPU', 'Tarjetas Video'), ('RAM', 'RAM'), ('STO', 'Disco')]
    nombre = models.CharField(max_length=200)
    marca = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    categoria = models.CharField(max_length=10, choices=CATEGORIAS)
    imagen = models.ImageField(upload_to='productos/', null=True, blank=True)
    def __str__(self): return self.nombre

class Cliente(models.Model):
    nombre = models.CharField(max_length=200)
    telefono = models.CharField(max_length=20)
    def __str__(self): return self.nombre

class Venta(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    fecha = models.DateTimeField(auto_now_add=True)

class DetalleVenta(models.Model):
    venta = models.ForeignKey(Venta, on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField()