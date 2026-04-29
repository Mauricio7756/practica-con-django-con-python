# -*- coding: utf-8 -*-
"""
Tests unitarios para validar el sistema de inventario.
Cubre todos los modelos y validadores con casos nominales y de borde.
"""

from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.db.models import Sum
from decimal import Decimal

from empleados_mike.models import Departamento, Empleado, Cliente, Producto, Venta, DetalleVenta
from empleados_mike.validadores import ValidadorInventario


class ValidadorInventarioTests(TestCase):
    """Tests para los validadores centralizados."""
    
    def test_validar_producto_valido(self):
        """Test: Validación de producto correcto."""
        try:
            ValidadorInventario.validar_producto(
                nombre="Laptop",
                precio=Decimal('1500.00'),
                stock=10,
                marca="HP"
            )
        except ValidationError:
            self.fail("Producto válido generó excepción")
    
    def test_validar_producto_nombre_vacio(self):
        """Test: Producto sin nombre debe fallar."""
        with self.assertRaises(ValidationError):
            ValidadorInventario.validar_producto(
                nombre="",
                precio=Decimal('1500.00'),
                stock=10
            )
    
    def test_validar_producto_precio_negativo(self):
        """Test: Precio negativo debe fallar."""
        with self.assertRaises(ValidationError):
            ValidadorInventario.validar_producto(
                nombre="Laptop",
                precio=Decimal('-100.00'),
                stock=10
            )
    
    def test_validar_producto_stock_negativo(self):
        """Test: Stock negativo debe fallar."""
        with self.assertRaises(ValidationError):
            ValidadorInventario.validar_producto(
                nombre="Laptop",
                precio=Decimal('1500.00'),
                stock=-5
            )
    
    def test_validar_cliente_valido(self):
        """Test: Validación de cliente correcto."""
        try:
            ValidadorInventario.validar_cliente(
                nombre="Juan Pérez",
                telefono="+56912345678",
                email="juan@example.com"
            )
        except ValidationError:
            self.fail("Cliente válido generó excepción")
    
    def test_validar_cliente_sin_nombre(self):
        """Test: Cliente sin nombre debe fallar."""
        with self.assertRaises(ValidationError):
            ValidadorInventario.validar_cliente(
                nombre="",
                telefono="+56912345678"
            )
    
    def test_validar_cliente_telefono_corto(self):
        """Test: Teléfono muy corto debe fallar."""
        with self.assertRaises(ValidationError):
            ValidadorInventario.validar_cliente(
                nombre="Juan",
                telefono="123"
            )
    
    def test_validar_cliente_email_invalido(self):
        """Test: Email inválido debe fallar."""
        with self.assertRaises(ValidationError):
            ValidadorInventario.validar_cliente(
                nombre="Juan",
                email="email_invalido"
            )
    
    def test_sanitizar_entrada(self):
        """Test: Sanitización de entrada funciona correctamente."""
        entrada = "  Texto  con   espacios  "
        resultado = ValidadorInventario.sanitizar_entrada(entrada)
        self.assertEqual(resultado, "Texto con espacios")
    
    def test_validar_stock_disponible(self):
        """Test: Verificación de stock disponible."""
        # Crear producto
        producto = Producto.objects.create(
            nombre="Mouse",
            marca="Logitech",
            precio=Decimal('25.00'),
            stock=5,
            categoria="Periféricos"
        )
        
        # Stock suficiente
        try:
            ValidadorInventario.validar_stock_disponible(producto, 3)
        except ValidationError:
            self.fail("Stock disponible generó excepción")
        
        # Stock insuficiente
        with self.assertRaises(ValidationError):
            ValidadorInventario.validar_stock_disponible(producto, 10)


class ModeloProductoTests(TestCase):
    """Tests para el modelo Producto."""
    
    def setUp(self):
        """Preparación para cada test."""
        self.producto = Producto.objects.create(
            nombre="Monitor LG",
            marca="LG",
            precio=Decimal('350.00'),
            stock=8,
            categoria="Monitores"
        )
    
    def test_crear_producto(self):
        """Test: Crear producto exitosamente."""
        self.assertEqual(self.producto.nombre, "Monitor LG")
        self.assertEqual(self.producto.stock, 8)
        self.assertEqual(self.producto.precio, Decimal('350.00'))
    
    def test_actualizar_stock(self):
        """Test: Actualizar stock de producto."""
        self.producto.stock = 5
        self.producto.save()
        
        producto_actualizado = Producto.objects.get(pk=self.producto.pk)
        self.assertEqual(producto_actualizado.stock, 5)
    
    def test_producto_str(self):
        """Test: Representación en string del producto."""
        self.assertEqual(str(self.producto), "Monitor LG")
    
    def test_producto_precio_maximo(self):
        """Test: Producto con precio máximo permitido."""
        producto = Producto.objects.create(
            nombre="Servidor",
            marca="Dell",
            precio=Decimal('999999.99'),
            stock=1,
            categoria="Servidores"
        )
        self.assertEqual(producto.precio, Decimal('999999.99'))


class ModeloClienteTests(TestCase):
    """Tests para el modelo Cliente."""
    
    def setUp(self):
        """Preparación para cada test."""
        self.cliente = Cliente.objects.create(
            nombre="Carlos López",
            telefono="+56912345678",
            email="carlos@example.com"
        )
    
    def test_crear_cliente(self):
        """Test: Crear cliente exitosamente."""
        self.assertEqual(self.cliente.nombre, "Carlos López")
        self.assertEqual(self.cliente.email, "carlos@example.com")
    
    def test_cliente_email_unico(self):
        """Test: Email único en clientes."""
        with self.assertRaises(Exception):  # IntegrityError
            Cliente.objects.create(
                nombre="Otro Cliente",
                email="carlos@example.com"  # Email duplicado
            )
    
    def test_cliente_sin_telefono(self):
        """Test: Cliente sin teléfono es válido."""
        cliente = Cliente.objects.create(
            nombre="Ana García",
            email="ana@example.com"
        )
        self.assertIsNone(cliente.telefono)
    
    def test_cliente_str(self):
        """Test: Representación en string del cliente."""
        self.assertEqual(str(self.cliente), "Carlos López")


class ModeloEmpleadoTests(TestCase):
    """Tests para el modelo Empleado."""
    
    def setUp(self):
        """Preparación para cada test."""
        self.user = User.objects.create_user(
            username="jsmith",
            password="pass123"
        )
        self.depto = Departamento.objects.create(
            nombre="Ventas",
            descripcion="Equipo de ventas"
        )
        self.empleado = Empleado.objects.create(
            user=self.user,
            puesto="Gerente de Ventas",
            departamento=self.depto
        )
    
    def test_crear_empleado(self):
        """Test: Crear empleado exitosamente."""
        self.assertEqual(self.empleado.puesto, "Gerente de Ventas")
        self.assertEqual(self.empleado.user.username, "jsmith")
    
    def test_empleado_relacion_usuario(self):
        """Test: Relación correcta con Usuario."""
        self.assertEqual(self.empleado.user.id, self.user.id)
    
    def test_empleado_relacion_departamento(self):
        """Test: Relación correcta con Departamento."""
        self.assertEqual(self.empleado.departamento.nombre, "Ventas")


class ModeloVentaTests(TestCase):
    """Tests para el modelo Venta."""
    
    def setUp(self):
        """Preparación para cada test."""
        self.cliente = Cliente.objects.create(nombre="Roberto Gómez")
        self.producto = Producto.objects.create(
            nombre="Teclado",
            marca="Corsair",
            precio=Decimal('80.00'),
            stock=20,
            categoria="Periféricos"
        )
        self.venta = Venta.objects.create(
            cliente=self.cliente,
            total=Decimal('160.00')
        )
    
    def test_crear_venta(self):
        """Test: Crear venta exitosamente."""
        self.assertEqual(self.venta.cliente.nombre, "Roberto Gómez")
        self.assertEqual(self.venta.total, Decimal('160.00'))
    
    def test_crear_detalle_venta(self):
        """Test: Crear detalle de venta."""
        detalle = DetalleVenta.objects.create(
            venta=self.venta,
            producto=self.producto,
            cantidad=2
        )
        
        self.assertEqual(detalle.venta.id, self.venta.id)
        self.assertEqual(detalle.cantidad, 2)
    
    def test_calcular_subtotal(self):
        """Test: Subtotal se calcula correctamente."""
        detalle = DetalleVenta.objects.create(
            venta=self.venta,
            producto=self.producto,
            cantidad=2
        )
        
        subtotal_esperado = self.producto.precio * 2
        self.assertEqual(detalle.subtotal, subtotal_esperado)
    
    def test_multiple_productos_en_venta(self):
        """Test: Una venta puede tener múltiples productos."""
        producto2 = Producto.objects.create(
            nombre="Monitor",
            marca="LG",
            precio=Decimal('250.00'),
            stock=5,
            categoria="Monitores"
        )
        
        DetalleVenta.objects.create(
            venta=self.venta,
            producto=self.producto,
            cantidad=2
        )
        DetalleVenta.objects.create(
            venta=self.venta,
            producto=producto2,
            cantidad=1
        )
        
        self.assertEqual(self.venta.detalles.count(), 2)


class VistasAutenticacionTests(TestCase):
    """Tests para vistas de autenticación."""
    
    def setUp(self):
        """Preparación para cada test."""
        self.client = Client()
        self.user = User.objects.create_user(
            username="testuser",
            password="testpass123"
        )
    
    def test_login_usuario_valido(self):
        """Test: Login con credenciales válidas."""
        response = self.client.login(username="testuser", password="testpass123")
        self.assertTrue(response)
    
    def test_login_usuario_invalido(self):
        """Test: Login con credenciales inválidas."""
        response = self.client.login(username="testuser", password="wrongpass")
        self.assertFalse(response)
    
    def test_acceso_sin_autenticacion(self):
        """Test: Acceso a vistas protegidas sin login."""
        response = self.client.get('/empleado/listar/')
        self.assertEqual(response.status_code, 302)  # Redirect a login


class VistasListadoTests(TestCase):
    """Tests para vistas de listado."""
    
    def setUp(self):
        """Preparación para cada test."""
        self.user = User.objects.create_user(
            username="testuser",
            password="testpass123"
        )
        self.client = Client()
        self.client.login(username="testuser", password="testpass123")
        
        # Crear datos de prueba
        for i in range(15):
            Producto.objects.create(
                nombre=f"Producto {i}",
                marca=f"Marca {i}",
                precio=Decimal('100.00'),
                stock=10,
                categoria="Varios"
            )
    
    def test_paginacion_productos(self):
        """Test: Paginación en listado de productos (10 por página)."""
        response = self.client.get('/producto/listar/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['productos']), 10)
    
    def test_busqueda_producto(self):
        """Test: Búsqueda de producto por nombre."""
        response = self.client.get('/producto/listar/?search=Producto%201')
        self.assertEqual(response.status_code, 200)


class CasosDeBordeTests(TestCase):
    """Tests para casos de borde y situaciones extremas."""
    
    def test_producto_stock_cero(self):
        """Test: Producto con stock 0 es válido pero no vendible."""
        producto = Producto.objects.create(
            nombre="Agotado",
            marca="Test",
            precio=Decimal('50.00'),
            stock=0,
            categoria="Test"
        )
        self.assertEqual(producto.stock, 0)
    
    def test_cliente_nombre_largo(self):
        """Test: Cliente con nombre muy largo (límite 200 caracteres)."""
        nombre_largo = "A" * 200
        cliente = Cliente.objects.create(
            nombre=nombre_largo,
            email="test@example.com"
        )
        self.assertEqual(len(cliente.nombre), 200)
    
    def test_venta_sin_detalles(self):
        """Test: Venta se puede crear sin detalles (después se agregan)."""
        cliente = Cliente.objects.create(nombre="Test")
        venta = Venta.objects.create(
            cliente=cliente,
            total=Decimal('0.00')
        )
        self.assertEqual(venta.detalles.count(), 0)
    
    def test_departamento_sin_empleados(self):
        """Test: Departamento sin empleados es válido."""
        depto = Departamento.objects.create(
            nombre="Nuevo Depto",
            descripcion="Todavía sin empleados"
        )
        self.assertEqual(Empleado.objects.filter(departamento=depto).count(), 0)


class IntegracionTests(TestCase):
    """Tests de integración entre múltiples modelos."""
    
    def setUp(self):
        """Preparación para cada test."""
        self.cliente = Cliente.objects.create(nombre="Cliente Test")
        self.producto = Producto.objects.create(
            nombre="Producto Test",
            marca="Test",
            precio=Decimal('100.00'),
            stock=10,
            categoria="Test"
        )
    
    def test_flujo_completo_venta(self):
        """Test: Flujo completo de creación de venta."""
        # 1. Crear venta
        venta = Venta.objects.create(
            cliente=self.cliente,
            total=Decimal('200.00')
        )
        
        # 2. Agregar detalles
        detalle = DetalleVenta.objects.create(
            venta=venta,
            producto=self.producto,
            cantidad=2
        )
        
        # 3. Verificar relaciones
        self.assertEqual(venta.detalles.count(), 1)
        self.assertEqual(detalle.producto.nombre, "Producto Test")
        self.assertEqual(venta.cliente.nombre, "Cliente Test")
    
    def test_estadisticas_ventas(self):
        """Test: Cálculo de estadísticas de ventas."""
        # Crear múltiples ventas
        for i in range(3):
            Venta.objects.create(
                cliente=self.cliente,
                total=Decimal('100.00')
            )
        
        # Calcular estadísticas
        stats = Venta.objects.aggregate(total=Sum('total'))
        self.assertEqual(stats['total'], Decimal('300.00'))


# ============================================================
# Instrucciones para ejecutar los tests:
#
# python manage.py test                    # Ejecutar todos los tests
# python manage.py test empleados_mike.tests.ValidadorInventarioTests  # Una clase específica
# python manage.py test empleados_mike.tests.ModeloProductoTests.test_crear_producto  # Un test específico
# python manage.py test --verbosity=2      # Con más detalle
# ============================================================
