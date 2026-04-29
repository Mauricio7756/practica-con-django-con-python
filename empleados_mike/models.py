from django.db import models
from django.contrib.auth.models import User

class Perfil(models.Model):
    """Perfil extendido del usuario con información adicional"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='perfil')
    foto_perfil = models.ImageField(upload_to='perfiles/', null=True, blank=True)
    telefono = models.CharField(max_length=20, blank=True)
    empresa = models.CharField(max_length=200, blank=True)
    bio = models.TextField(max_length=500, blank=True)
    ubicacion = models.CharField(max_length=200, blank=True)
    sitio_web = models.URLField(blank=True)
    fecha_actualizado = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name_plural = "Perfiles"
    
    def __str__(self):
        return f"Perfil de {self.user.username}"

class Departamento(models.Model):
    nombre = models.CharField(max_length=100, db_index=True)
    descripcion = models.TextField()
    
    class Meta:
        ordering = ['nombre']
        verbose_name_plural = "Departamentos"
    
    def __str__(self): 
        return self.nombre

class Empleado(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    puesto = models.CharField(max_length=100, db_index=True)
    departamento = models.ForeignKey(Departamento, on_delete=models.CASCADE)
    fecha_inicio = models.DateField(auto_now_add=True)
    
    class Meta:
        ordering = ['-fecha_inicio']
        verbose_name_plural = "Empleados"
    
    def __str__(self): 
        return f"{self.user.username} - {self.puesto}"

class Producto(models.Model):
    CATEGORIAS = [('CPU', 'Procesadores'), ('GPU', 'Tarjetas Video'), ('RAM', 'RAM'), ('STO', 'Disco')]
    nombre = models.CharField(max_length=200, db_index=True)
    marca = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=10, decimal_places=2, db_index=True)
    stock = models.PositiveIntegerField(default=0)
    categoria = models.CharField(max_length=10, choices=CATEGORIAS, db_index=True)
    imagen = models.ImageField(upload_to='productos/', null=True, blank=True)
    
    class Meta:
        ordering = ['nombre']
        verbose_name_plural = "Productos"
        indexes = [
            models.Index(fields=['categoria', 'precio']),
        ]
    
    def __str__(self): 
        return self.nombre
    
class Cliente(models.Model):
    nombre = models.CharField(max_length=200, db_index=True)
    telefono = models.CharField(max_length=20)
    
    class Meta:
        ordering = ['nombre']
        verbose_name_plural = "Clientes"
    
    def __str__(self): 
        return self.nombre

class Venta(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    fecha = models.DateTimeField(auto_now_add=True, db_index=True)
    
    class Meta:
        ordering = ['-fecha']
        verbose_name_plural = "Ventas"
    
    def __str__(self): 
        return f"Venta #{self.id} - {self.cliente.nombre}"

class DetalleVenta(models.Model):
    venta = models.ForeignKey(Venta, on_delete=models.CASCADE, related_name='detalles')
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField()
    
    class Meta:
        verbose_name_plural = "Detalles de Venta"
    
    @property
    def subtotal(self):
        return self.producto.precio * self.cantidad
    
    def __str__(self):
        return f"{self.producto.nombre} x{self.cantidad}"


# Signals para crear perfil automáticamente
from django.db.models.signals import post_save
from django.dispatch import receiver

@receiver(post_save, sender=User)
def crear_perfil_usuario(sender, instance, created, **kwargs):
    """Crea un perfil automáticamente cuando se crea un usuario"""
    if created:
        Perfil.objects.get_or_create(user=instance)