# 🎯 Core Main Inventario - Sistema de Gestión de Inventario

[![Django](https://img.shields.io/badge/Django-4.2.8-092E20?style=flat&logo=django)](https://www.djangoproject.com/)
[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=flat&logo=python)](https://www.python.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-336791?style=flat&logo=postgresql)](https://www.postgresql.org/)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?style=flat&logo=docker)](https://www.docker.com/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## 📋 Descripción

**Core Main Inventario** es un sistema web de gestión de inventario construido con Django que permite:

✅ **CRUD Completo**: Empleados, Productos, Clientes, Ventas  
✅ **Validación Centralizada**: Toda lógica en clase `ValidadorInventario`  
✅ **Multiidioma**: Español/Inglés (i18n integrado)  
✅ **Base de Datos Flexible**: SQLite (desarrollo) o PostgreSQL (producción)  
✅ **Docker Ready**: Despliegue con Docker Compose  
✅ **Logging Auditable**: Errores y auditoría automáticos  
✅ **Código Limpio**: Instrucciones automáticas en Copilot  

---

## 🚀 Inicio Rápido (3 Pasos)

### Opción A: Docker + PostgreSQL (RECOMENDADO)

```bash
# 1. Copiar configuración
copy .env.example .env

# 2. Ejecutar inicialización
scripts\init_docker_db.bat          # Windows
# O en Linux/Mac:
bash scripts/init_docker_db.sh

# 3. Listo
# Django → http://localhost:8000
# PgAdmin → http://localhost:5050
```

### Opción B: Desarrollo Local (SQLite)

```bash
python -m venv venv
venv\Scripts\activate                # Windows
pip install -r requierements.txt
python manage.py migrate
python create_test_user.py
python manage.py runserver
# http://localhost:8000
```

---

## 📁 Estructura

```
core_main_inventario/
├── empleados_mike/              # App principal Django
│   ├── models.py               # 7 modelos (Empleado, Producto, etc)
│   ├── views.py                # Class-Based Views para CRUD
│   ├── validadores.py          # Validación centralizada ⭐
│   ├── utils_logging.py         # Sistema logging profesional
│   └── Formularios/            # Forms
├── templates/                  # HTML + i18n (es/en)
├── locale/                     # Traducciones (.po, .mo)
├── static/                     # CSS, JS
├── .github/
│   ├── copilot-instructions.md # Guía para IA/Copilot
│   └── hooks/                  # Auto-compilar traducciones
├── docker-compose.yml          # PostgreSQL + Django + PgAdmin
├── Dockerfile                  # Imagen Docker
├── requierements.txt           # Dependencias (completas)
├── QUICKSTART.md               # ⭐ Lee esto primero
├── MIGRACION_SQLITE_A_POSTGRESQL.md
└── scripts/
    ├── init_docker_db.bat      # Windows inicialización
    └── init_docker_db.sh       # Unix inicialización
```

---

## 🔑 Características

### Seguridad
- ✅ Password validators activos (min 8 caracteres)
- ✅ CSRF protection en todos los formularios
- ✅ Authentication y Permisos Django
- ✅ Comunicación HTTPS ready (ALLOWED_HOSTS configurable)

### Base de Datos
- ✅ **SQLite** para desarrollo local (cero config)
- ✅ **PostgreSQL 15** para producción (ACID, concurrencia)
- ✅ Transacciones ACID `ATOMIC_REQUESTS=True`
- ✅ Pool de conexiones `CONN_MAX_AGE=600`
- ✅ Migraciones automáticas (`python manage.py migrate`)

### Internacionalización (i18n)
- ✅ Español (es) - Default
- ✅ English (en)
- ✅ Selector de idioma en navbar
- ✅ Hook automático: compilar traducciones al editar `.po`

### Logging Profesional
- ✅ Errores → `logs/errores.log` (RotatingFileHandler, 5MB max)
- ✅ Auditoría → `logs/auditoria.log` (cambios de datos)
- ✅ Auto-rotación (3 backups)
- ✅ Timestamps e información contextual

### Validación
- ✅ **Clase `ValidadorInventario`**: única fuente de validación
- ✅ NO lógica duplicada en vistas
- ✅ Excepciones personalizadas capturables
- ✅ Mensajes de error claros al usuario

---

## 🛠️ Configuración

### Variables de Entorno (.env)

```env
# ========== DJANGO ==========
DEBUG=True
SECRET_KEY=your-secret-key
ALLOWED_HOSTS=localhost,127.0.0.1

# ========== BASE DE DATOS ==========
DB_ENGINE=postgresql          # o 'sqlite3'
DB_NAME=infoga_db
DB_USER=mike
DB_PASSWORD=secret
DB_HOST=localhost             # o 'db' si usas Docker
DB_PORT=5432

# ========== EMAIL (Producción) ==========
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=tu@email.com
EMAIL_HOST_PASSWORD=app-password
EMAIL_USE_TLS=True

# ========== i18n ==========
LANGUAGE_CODE=es
TIME_ZONE=America/Mexico_City
```

---

## 📚 Documentación

| Documento | Contenido |
|-----------|-----------|
| [QUICKSTART.md](QUICKSTART.md) | **Inicio rápido en 3 pasos** ⭐ |
| [.github/copilot-instructions.md](.github/copilot-instructions.md) | Convenciones de código (CBV, validadores, i18n) |
| [MIGRACION_SQLITE_A_POSTGRESQL.md](MIGRACION_SQLITE_A_POSTGRESQL.md) | Guía: cambiar de BD + troubleshooting |
| [CHECKLIST_FINAL_COMPLETO.md](CHECKLIST_FINAL_COMPLETO.md) | Especificación de features |
| [CHECKLIST_I18N_RAPIDA.md](CHECKLIST_I18N_RAPIDA.md) | Guía de traducción |

---

## 🐳 Docker Commands

```bash
# Levantar PostgreSQL
docker-compose up -d db

# Ejecutar server Django
docker-compose up -d web

# Ver logs
docker-compose logs -f web
docker-compose logs -f db

# Ejecutar migraciones
docker-compose exec web python manage.py migrate

# Acceder a shell Django
docker-compose exec web python manage.py shell

# Parar todo
docker-compose down

# Limpiar volúmenes (⚠️ BORRA DATOS)
docker-compose down -v
```

---

## 📦 Dependencias

```python
Django==4.2.8                  # Web framework
psycopg2-binary==2.9.9         # PostgreSQL driver
pillow==12.1.0                 # Procesamiento de imágenes
qrcode==8.2                    # Generación de QR
python-decouple==3.8           # Variables de entorno
python-dotenv==1.0.0           # .env loader
colorama==0.4.6                # Colores en terminal
requests==2.31.0               # HTTP requests
```

---

## 🔐 Credenciales Default

**PostgreSQL (Docker):**
- Usuario: `mike`
- Contraseña: `secret`
- BD: `infoga_db`

**PgAdmin Web UI:**
- Email: `admin@example.com`
- Contraseña: `admin`
- URL: http://localhost:5050

**Usuario Django:** (Crear con `python create_test_user.py`)

---

## ⚙️ Operaciones Comunes

### Crear Migración (después de cambiar modelos)
```bash
python manage.py makemigrations
python manage.py migrate
```

### Compilar Traducciones
```bash
python compile_translations.py
```

### Tests
```bash
python manage.py test empleados_mike
```

### Entrar al Shell Django
```bash
python manage.py shell
>>> from empleados_mike.models import Empleado
>>> e = Empleado.objects.first()
```

---

## 🚨 Troubleshooting

| Problema | Solución |
|----------|----------|
| Puerto 5432 en uso | Cambiar en `.env`: `DB_PORT=5433` |
| "relation does not exist" | `python manage.py migrate` |
| Traducciones no se actualizan | `python compile_translations.py` |
| Permission denied en .sh | `chmod +x scripts/init_docker_db.sh` |
| Docker no instala psycopg2 | Ya incluido en `requierements.txt` |

---

## 🌍 Stack Tecnológico

- **Backend**: Django 4.2.8 (Python 3.11)
- **Base de Datos**: PostgreSQL 15 (producción) / SQLite (desarrollo)
- **Contenerización**: Docker + Docker Compose
- **Email**: SMTP configurable (SMTP, Console)
- **Servidor Web**: Gunicorn ready (producción)
- **Admin**: PgAdmin (gestión visual de BD)
- **Logging**: Python logging + RotatingFileHandler

---

## 📈 Próximos Pasos

1. ✅ **Leer [QUICKSTART.md](QUICKSTART.md)** — Empezar en 3 pasos
2. ⏳ **Revisar [.github/copilot-instructions.md](.github/copilot-instructions.md)** — Convenciones
3. ⏳ **Crear primer modelo** — Ver `empleados_mike/models.py`
4. ⏳ **Agregar traducciones** — [CHECKLIST_I18N_RAPIDA.md](CHECKLIST_I18N_RAPIDA.md)
5. ⏳ **Desplegar en producción** — Cambiar `DEBUG=False`

---

## 💡 Tips Importantes

- 🔗 **Validación**: Siempre usa `ValidadorInventario` — NO en vistas
- 📝 **Traducción**: Usa `_("text")` en Python, `{% trans %}` en HTML
- 🐳 **Docker**: Hot-reload automático cuando cambias código
- 📊 **Logs**: Revisa `logs/errores.log` cuando algo falla
- 🌐 **BD**: Cambia entre SQLite/PostgreSQL solo en `.env`

---

## 📄 Licencia

MIT License - [Ver LICENSE](LICENSE)

---

**¿Preguntas?**

1. Lee [QUICKSTART.md](QUICKSTART.md)
2. Revisa [MIGRACION_SQLITE_A_POSTGRESQL.md](MIGRACION_SQLITE_A_POSTGRESQL.md)
3. Chequea logs en `logs/errores.log`
4. Consulta [.github/copilot-instructions.md](.github/copilot-instructions.md) para convenciones

**Bienvenido a Core Main Inventario! 🚀**
