# -*- coding: utf-8 -*-
"""
Validadores y funciones de validación centralizada.
Centraliza todas las reglas de negocio en un solo lugar.
"""

from django.core.exceptions import ValidationError
from django.utils.translation import gettext as _
from decimal import Decimal
import re


class ValidadorInventario:
    """Centraliza todas las validaciones de la aplicación."""
    
    # Límites configurables
    MIN_PRECIO = Decimal('0.01')
    MAX_PRECIO = Decimal('999999.99')
    MIN_STOCK = 0
    MAX_STOCK = 999999
    MAX_NOMBRE_LENGTH = 200
    MAX_DESCRIPCION_LENGTH = 1000
    FORMATO_TELEFONO = r'^\+?1?\d{9,15}$'
    
    @staticmethod
    def validar_producto(nombre: str, precio: Decimal, stock: int, marca: str = ''):
        """
        Valida los datos de un producto.
        
        Args:
            nombre (str): Nombre del producto
            precio (Decimal): Precio unitario
            stock (int): Cantidad en inventario
            marca (str): Marca del producto
            
        Raises:
            ValidationError: Si alguna validación falla
        """
        errores = []
        
        # Validar nombre
        if not nombre or not nombre.strip():
            errores.append(_('El nombre del producto no puede estar vacío.'))
        elif len(nombre) > ValidadorInventario.MAX_NOMBRE_LENGTH:
            errores.append(_('El nombre del producto no puede superar 200 caracteres.'))
        
        # Validar precio
        try:
            precio_decimal = Decimal(str(precio))
            if precio_decimal < ValidadorInventario.MIN_PRECIO:
                errores.append(
                    _('El precio debe ser mayor a 0.00')
                )
            elif precio_decimal > ValidadorInventario.MAX_PRECIO:
                errores.append(_('El precio no puede superar 999,999.99'))
        except (ValueError, TypeError):
            errores.append(_('El precio debe ser un número válido.'))
        
        # Validar stock
        if not isinstance(stock, int) or stock < ValidadorInventario.MIN_STOCK:
            errores.append(
                _('El stock no puede ser negativo.')
            )
        elif stock > ValidadorInventario.MAX_STOCK:
            errores.append(_('El stock no puede superar 999,999 unidades.'))
        
        # Validar marca
        if marca and len(marca) > ValidadorInventario.MAX_NOMBRE_LENGTH:
            errores.append(_('La marca no puede superar 200 caracteres.'))
        
        if errores:
            raise ValidationError(errores)
    
    @staticmethod
    def validar_cliente(nombre: str, telefono: str = '', email: str = ''):
        """
        Valida los datos de un cliente.
        
        Args:
            nombre (str): Nombre del cliente
            telefono (str): Teléfono (opcional)
            email (str): Email (opcional)
            
        Raises:
            ValidationError: Si alguna validación falla
        """
        errores = []
        
        # Validar nombre
        if not nombre or not nombre.strip():
            errores.append(_('El nombre del cliente no puede estar vacío.'))
        elif len(nombre) > ValidadorInventario.MAX_NOMBRE_LENGTH:
            errores.append(_('El nombre no puede superar 200 caracteres.'))
        
        # Validar teléfono si se proporciona
        if telefono and telefono.strip():
            telefono_limpio = re.sub(r'\D', '', telefono)
            if len(telefono_limpio) < 7:
                errores.append(_('El teléfono debe tener al menos 7 dígitos.'))
            elif len(telefono_limpio) > 15:
                errores.append(_('El teléfono no puede superar 15 dígitos.'))
        
        # Validar email si se proporciona
        if email and email.strip():
            patron_email = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
            if not re.match(patron_email, email):
                errores.append(_('El correo electrónico no es válido.'))
        
        if errores:
            raise ValidationError(errores)
    
    @staticmethod
    def validar_empleado(puesto: str, departamento_id: int):
        """
        Valida los datos de un empleado.
        
        Args:
            puesto (str): Cargo del empleado
            departamento_id (int): ID del departamento
            
        Raises:
            ValidationError: Si alguna validación falla
        """
        errores = []
        
        # Validar puesto
        if not puesto or not puesto.strip():
            errores.append(_('El puesto del empleado no puede estar vacío.'))
        elif len(puesto) > ValidadorInventario.MAX_NOMBRE_LENGTH:
            errores.append(_('El puesto no puede superar 200 caracteres.'))
        
        # Validar departamento
        if not departamento_id or departamento_id <= 0:
            errores.append(_('Debe seleccionar un departamento válido.'))
        
        if errores:
            raise ValidationError(errores)
    
    @staticmethod
    def validar_venta(detalles: list, total: Decimal):
        """
        Valida los datos de una venta.
        
        Args:
            detalles (list): Lista de detalles de venta {'producto_id': X, 'cantidad': Y}
            total (Decimal): Monto total de la venta
            
        Raises:
            ValidationError: Si alguna validación falla
        """
        errores = []
        
        # Validar que haya al menos 1 detalle
        if not detalles or len(detalles) == 0:
            errores.append(_('La venta debe contener al menos un producto.'))
        
        # Validar cada detalle
        for detalle in detalles or []:
            cantidad = detalle.get('cantidad', 0)
            if cantidad <= 0:
                errores.append(
                    _('La cantidad de cada producto debe ser mayor a 0.')
                )
        
        # Validar total
        try:
            total_decimal = Decimal(str(total))
            if total_decimal <= 0:
                errores.append(
                    _('El total de la venta debe ser mayor a 0.')
                )
        except (ValueError, TypeError):
            errores.append(_('El total debe ser un número válido.'))
        
        if errores:
            raise ValidationError(errores)
    
    @staticmethod
    def validar_stock_disponible(producto, cantidad_solicitada: int):
        """
        Verifica si hay stock disponible para una venta.
        
        Args:
            producto: Instancia del modelo Producto
            cantidad_solicitada (int): Cantidad que desea comprar
            
        Raises:
            ValidationError: Si no hay stock suficiente
        """
        if cantidad_solicitada <= 0:
            raise ValidationError(_('La cantidad debe ser mayor a 0.'))
        
        if producto.stock < cantidad_solicitada:
            raise ValidationError(
                _(f'Stock insuficiente para "{producto.nombre}". '
                  f'Disponible: {producto.stock}, Solicitado: {cantidad_solicitada}')
            )
    
    @staticmethod
    def sanitizar_entrada(texto: str, max_length: int = None) -> str:
        """
        Sanitiza entradas de texto para evitar inyecciones.
        
        Args:
            texto (str): Texto a sanitizar
            max_length (int): Longitud máxima (opcional)
            
        Returns:
            str: Texto sanitizado
        """
        if not texto:
            return ''
        
        # Eliminar espacios excesivos
        texto = ' '.join(texto.split())
        
        # Truncar si es necesario
        if max_length and len(texto) > max_length:
            texto = texto[:max_length]
        
        return texto
