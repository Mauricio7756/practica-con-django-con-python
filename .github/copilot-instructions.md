# Instrucciones de Proyecto: Sistema de Inventario Django

## Descripción General
Sistema Django para gestión de inventario (`core_main_inventario`). Aplicación única `empleados_mike` con CRUD completo para empleados, clientes, productos y ventas. Stack: Django + PostgreSQL (Docker) / SQLite (local) + i18n (es/en).

---

## Code Style

### Python (Django)
- **Vistas**: Usar Class-Based Views (`CreateView`, `ListView`, `UpdateView`, `DeleteView`) para CRUD estándar. Function-based views solo para lógica especializada (auth, perfil).
- **Modelos**: Nombrar con singular: `Producto`, `Empleado`. Relaciones con `ForeignKey` y `on_delete=models.CASCADE`.
- **Formularios**: Colocar en carpeta `Formularios/` (estructura existente). Usar `forms.ModelForm` con `Meta` configuration.
- **Validación**: Toda validación binacional centralizada en clase `ValidadorInventario` ([validadores.py](../empleados_mike/validadores.py)). NO duplicar lógica en vistas.
  - Reutilizar métodos: `validar_producto()`, `validar_cliente()`, `validar_empleado()`, `validar_venta()`
- **Logging**: Usar `utils_logging.py` (RotatingFileHandler). Logs van a `logs/errores.log` y `logs/auditoria.log`.

### HTML/Templates
- Base templates: [base_auth_3d.html](../templates/base_auth_3d.html), [base_gestion_3d.html](../templates/base_gestion_3d.html), [base_venta_3d.html](../templates/base_venta_3d.html)
- Usar `{% load i18n %}` y `{% trans "text" %}` o `{% blocktrans %}` para traducibles.
- Selector de idioma reutilizable: [language_selector_bootstrap.html](../templates/includes/language_selector_bootstrap.html) o [language_selector.html](../templates/includes/language_selector.html)

---

## Arquitectura

### Modelos Clave
- **Perfil** (FK → User): Roles/permisos de usuario
- **Departamento** (1:N → Empleado)
- **Empleado** (FK → Departamento, User)
- **Producto** (Catálogo: código, nombre, precio, stock)
- **Cliente** (Contactos: nombre, email, teléfono)
- **Venta** (FK → Cliente): Encabezado de venta
- **DetalleVenta** (FK → Venta, Producto): Líneas de venta

Ver [models.py](../empleados_mike/models.py) para definiciones completas.

### Flujo de Rutas
- Auth: login, logout, registro, password reset → `empleados_mike/urls.py`
- CRUD Empleado: `/empleado/`, `/empleado/crear/`, `/empleado/<id>/editar/`, `/empleado/<id>/eliminar/`
- CRUD Producto, Cliente, Venta: Estructura similar
- Perfil usuario: `/perfil/`

---

## Build and Test

### Instalar Dependencias
```bash
pip install -r requierements.txt
```
Ahora incluye: Django, python-decouple, python-dotenv, psycopg2-binary, Pillow, qrcode, colorama.

### ⚡ Opción 1: Desarrollo Local (SQLite + venv)
```bash
# Crear venv
python -m venv venv
venv\Scripts\activate  # Windows o: source venv/bin/activate (Mac/Linux)

# Instalar dependencias
pip install -r requierements.txt

# Migraciones
python manage.py migrate

# Usuario de prueba
python create_test_user.py

# Compilar traducciones
python compile_translations.py

# Ejecutar servidor
python manage.py runserver
# Abre http://localhost:8000
```

**Ventaja**: Cero configuración, SQLite integrado en el proyecto.
**Desventaja**: No concurrente, no apto para producción.

### 🐳 Opción 2: Docker + PostgreSQL (RECOMENDADO para Producción)
```bash
# Ver MIGRACION_SQLITE_A_POSTGRESQL.md para instrucciones completas

# Levantante PostgreSQL:
docker-compose up -d db

# Ejecutar migraciones:
docker-compose run web python manage.py migrate

# O usar script automatizado:
./scripts/init_docker_db.sh       # Linux/Mac
scripts\init_docker_db.bat         # Windows
```

Incluye:
- **PostgreSQL 15** en contenedor
- **PgAdmin** en http://localhost:5050 (admin / admin)
- **Persistencia**: datos en volumen `postgres_data`
- **Salud**: healthcheck automático

Ver [docker-compose.yml](../docker-compose.yml) y [MIGRACION_SQLITE_A_POSTGRESQL.md](../MIGRACION_SQLITE_A_POSTGRESQL.md) para detalles.

### Migraciones
```bash
python manage.py migrate
```

### Crear Usuario de Prueba
```bash
python create_test_user.py  # Script en root del proyecto
```

### Recompilar Traducciones
```bash
python compile_translations.py  # Genera .mo files desde .po
```

### Tests
- Archivos test: [test_completo.py](../empleados_mike/test_completo.py), [tests.py](../empleados_mike/tests.py)
- Ejecutar: `python manage.py test empleados_mike`

---

## Convenciones

### i18n / Traducción
- **Configuración**: `settings.py`: `LANGUAGES = [('es', 'Español'), ('en', 'English')]`, `USE_I18N = True`, `LOCALE_PATHS = ['locale/']`
- **Archivos**: Carpeta `locale/es/LC_MESSAGES/` y `locale/en/LC_MESSAGES/` (django.po, django.mo)
- **En templates**: `{% load i18n %}` + `{% trans "text" %}` o `{% blocktrans %}...{% endblocktrans %}`
- **En Python (vistas)**: `from django.utils.translation import gettext_lazy as _` → `_("Mensaje")`
- Después de agregar strings: ejecutar `python compile_translations.py`
- **Checklist i18n**: Ver [CHECKLIST_I18N_RAPIDA.md](../CHECKLIST_I18N_RAPIDA.md)

### Perfiles y Permisos
- Usuario vinculado a `Perfil` (FK). Revisar [models.py](../empleados_mike/models.py) para campos de Perfil.
- Validar permisos en vistas con `login_required`, `permission_required`, o custom mixins si es necesario.

### Media y Archivos
- `MEDIA_URL = '/media/'`, `MEDIA_ROOT = 'media/'`
- Máximo upload: 50 MB
- Productos: archivos en `media/productos/`

### Validación Centralizada
- Clase `ValidadorInventario` en [validadores.py](../empleados_mike/validadores.py) es la única fuente de validación.
- Métodos: `validar_producto(...)`, `validar_cliente(...)`, `validar_empleado(...)`, `validar_venta(...)`
- Lanzar excepciones personalizadas (ej: `ValidationError`) desde métodos.
- Capturar en vistas y mostrar en contexto o mensajes al usuario.

### Logging
- Usar `from empleados_mike.utils_logging import crear_logger`
- Crear logger: `logger = crear_logger(__name__)`
- Archivo de errores: `logs/errores.log` (RotatingFileHandler, max 5MB, backup 3 files)
- Archivo de auditoría: `logs/auditoria.log` (para cambios auditar)

### Base de Datos

El proyecto soporta **SQLite** (desarrollo) y **PostgreSQL** (producción con Docker).

**Configuración** a través de `.env`:
```env
# SQLite (default)
DB_ENGINE=sqlite3

# O PostgreSQL
DB_ENGINE=postgresql
DB_NAME=infoga_db
DB_USER=mike
DB_PASSWORD=secret
DB_HOST=localhost
DB_PORT=5432
```

**Por defecto**: SQLite (`db.sqlite3`) - desarrollo local SOLO.
**Producción**: PostgreSQL con Docker. Ver [MIGRACION_SQLITE_A_POSTGRESQL.md](../MIGRACION_SQLITE_A_POSTGRESQL.md).

DEBUG = True (desarrollo). Cambiar a False en producción.

---

## Especificación y Documentación

Documentos principales (usar como referencia para nuevos features):
- [README.md](../README.md) — 📌 Descripción general del proyecto, inicio rápido
- [QUICKSTART.md](../QUICKSTART.md) — ⭐ Guía paso a paso para empezar (lee primero)
- [MIGRACION_SQLITE_A_POSTGRESQL.md](../MIGRACION_SQLITE_A_POSTGRESQL.md) — Base de datos: Docker + Local
- [CHECKLIST_FINAL_COMPLETO.md](../CHECKLIST_FINAL_COMPLETO.md) — Especificación funcional completa
- [CHECKLIST_I18N_RAPIDA.md](../CHECKLIST_I18N_RAPIDA.md) — Guía traducción
- [CHECKLIST_QA_I18N.md](../CHECKLIST_QA_I18N.md) — Testing traducción

---

## Gotchas y Consideraciones

⚠️ **Antes de ejecutar**:
1. Crear entorno virtual: `python -m venv venv` → `venv\Scripts\activate` (Windows)
2. Completar `requirements.txt` o instalar manualmente
3. Ejecutar migraciones: `python manage.py migrate`
4. Compilar traducciones: `python compile_translations.py`

⚠️ **Cambios en modelos**:
- Criar migración: `python manage.py makemigrations`
- Aplicar: `python manage.py migrate`
- Recompilar strings i18n si querés que aparezcan traducidos

⚠️ **Agregar nuevas strings traducibles**:
- Siempre usar `_()` o `{% trans %}` en templates
- Ejecutar `python compile_translations.py` después
- No olvidar traducir en `.po` files antes de compilar

---

## Convención de Nombres de Ramas (Opcional)

Si trabajas con Git, sugerido:
- `feature/nombre-feature` — Nuevas funcionalidades
- `bugfix/nombre-bug` — Correcciones
- `i18n/idioma` — Trabajos de traducción
- `test/nombre-test` — Tests y QA

---

## Próximos Pasos Sugeridos

1. **Completar requirements.txt** — Auditar dependencias reales
2. **Organizar settings.py** — Separar dev/prod configs
3. **Documentar API endpoints** — Si se expone REST
4. **Agregar más tests** — Cobertura >60% recomendado
5. **Crear custom Agente** — Si necesitas workflow especializado (ej: traducción)
