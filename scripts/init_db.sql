-- Script opcional de inicialización de PostgreSQL
-- Este script se ejecuta automáticamente cuando Docker levanta la BD

-- Crear extensiones útiles
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pg_trgm";  -- Para búsquedas full-text

-- Configurar codificación
SET client_encoding = 'UTF8';

-- Crear tablespace (opcional, útil para producción)
-- CREATE TABLESPACE fast_ssd LOCATION '/var/lib/postgresql/fast_ssd';
-- ALTER DATABASE infoga_db SET tablespace fast_ssd;

-- Insertar datos iniciales de ejemplo (descomentar si deseas)
-- INSERT INTO empleados_mike_departamento (nombre, descripcion, created_at) VALUES
-- ('Ventas', 'Departamento de Ventas', NOW()),
-- ('Almacén', 'Departamento de Almacén', NOW()),
-- ('Administrativo', 'Departamento Administrativo', NOW());

-- Crear índices para optimización (Django creará los suyos, pero puedes agregar más)
-- CREATE INDEX idx_empleado_departamento ON empleados_mike_empleado(departamento_id);
-- CREATE INDEX idx_venta_cliente ON empleados_mike_venta(cliente_id);
-- CREATE INDEX idx_detalleventa_venta ON empleados_mike_detalleventa(venta_id);
-- CREATE INDEX idx_detalleventa_producto ON empleados_mike_detalleventa(producto_id);

-- Configurar políticas de vacío y análisis automáticos
-- Nota: Estos parámetros no se pueden cambiar durante initdb, aplicarlos después si es necesario
-- ALTER DATABASE infoga_db SET autovacuum_vacuum_cost_delay = 100;
-- ALTER DATABASE infoga_db SET autovacuum_vacuum_cost_limit = 10000;

-- ¡Listo! Django (manage.py migrate) se encargará del resto.
