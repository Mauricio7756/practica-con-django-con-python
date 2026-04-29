# -*- coding: utf-8 -*-
"""
Sistema centralizado de logging para la aplicación de inventario.
Maneja registros de errores, auditoría y eventos importantes.
"""

import logging
import logging.handlers
from pathlib import Path
from datetime import datetime

# Crear directorio de logs si no existe
LOGS_DIR = Path(__file__).resolve().parent.parent / 'logs'
LOGS_DIR.mkdir(exist_ok=True)

# Configurar logger principal
def get_logger(name:str) -> logging.Logger:
    """
    Obtiene un logger configurado para la aplicación.
    
    Args:
        name (str): Nombre del logger (normalmente __name__)
        
    Returns:
        logging.Logger: Logger configurado
    """
    logger = logging.getLogger(name)
    
    if not logger.handlers:
        logger.setLevel(logging.DEBUG)
        
        # Handler para archivo de errores
        error_handler = logging.handlers.RotatingFileHandler(
            LOGS_DIR / 'errores.log',
            maxBytes=10485760,  # 10 MB
            backupCount=5,
            encoding='utf-8'
        )
        error_handler.setLevel(logging.ERROR)
        
        # Handler para archivo de cambios/auditoría
        audit_handler = logging.handlers.RotatingFileHandler(
            LOGS_DIR / 'auditoria.log',
            maxBytes=10485760,  # 10 MB
            backupCount=5,
            encoding='utf-8'
        )
        audit_handler.setLevel(logging.INFO)
        
        # Handler para consola (solo en DEBUG)
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.WARNING)
        
        # Formato detallado para logs
        detailed_formatter = logging.Formatter(
            '%(asctime)s | %(name)s | %(levelname)s | %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        
        error_handler.setFormatter(detailed_formatter)
        audit_handler.setFormatter(detailed_formatter)
        console_handler.setFormatter(detailed_formatter)
        
        logger.addHandler(error_handler)
        logger.addHandler(audit_handler)
        logger.addHandler(console_handler)
    
    return logger


# Logging de errores de base de datos
def log_error_db(mensaje: str, excepcion: Exception, usuario: str = 'Anonimo', extra: dict = None):
    """
    Registra errores de base de datos.
    
    Args:
        mensaje (str): Descripción del error
        excepcion (Exception): Excepción capturada
        usuario (str): Usuario que realizó la acción
        extra (dict): Información adicional
    """
    logger = get_logger(__name__)
    extra = extra or {}
    
    log_msg = f"[DB ERROR] {mensaje} | Usuario: {usuario} | Excepción: {str(excepcion)}"
    if extra:
        log_msg += f" | Extra: {extra}"
    
    logger.error(log_msg)


# Logging de acciones de auditoría
def log_auditoria(accion: str, modelo: str, usuario: str, detalles: dict = None):
    """
    Registra acciones de auditoría (crear, editar, eliminar).
    
    Args:
        accion (str): CREATE, UPDATE, DELETE
        modelo (str): Nombre del modelo afectado
        usuario (str): Usuario que realizó la acción
        detalles (dict): Información adicional
    """
    logger = get_logger(__name__)
    detalles = detalles or {}
    
    log_msg = f"[{accion}] Modelo: {modelo} | Usuario: {usuario}"
    if detalles:
        log_msg += f" | Detalles: {detalles}"
    
    logger.info(log_msg)


# Logging de operaciones críticas
def log_critico(evento: str, usuario: str, detalles: dict = None):
    """
    Registra eventos críticos de la aplicación.
    
    Args:
        evento (str): Descripción del evento crítico
        usuario (str): Usuario involucrado
        detalles (dict): Información adicional
    """
    logger = get_logger(__name__)
    detalles = detalles or {}
    
    log_msg = f"[CRÍTICO] {evento} | Usuario: {usuario}"
    if detalles:
        log_msg += f" | Detalles: {detalles}"
    
    logger.critical(log_msg)


# Logging de operaciones normales de negocio
def log_venta(usuario: str, cliente: str, total: float, cantidad_items: int):
    """Registra operaciones de venta."""
    logger = get_logger(__name__)
    msg = f"[VENTA_COMPLETADA] Usuario: {usuario} | Cliente: {cliente} | Total: ${total:.2f} | Items: {cantidad_items}"
    logger.info(msg)


def log_operacion_exitosa(operacion: str, modelo: str, usuario: str, id_objeto: int = None):
    """Registra operaciones exitosas."""
    logger = get_logger(__name__)
    msg = f"[EXITO] {operacion} {modelo}"
    if id_objeto:
        msg += f" (ID: {id_objeto})"
    msg += f" | Usuario: {usuario}"
    logger.info(msg)
