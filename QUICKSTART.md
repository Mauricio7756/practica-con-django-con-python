# 🚀 INICIO RÁPIDO - Core Main Inventario

## Descripción
Sistema de gestión de inventario con Django, PostgreSQL + Docker. Soporta desarrollo local con SQLite o producción con PostgreSQL contenorizado.

---

## ⚡ En 3 Pasos (Docker)

### 1️⃣ Copiar Configuración
```bash
copy .env.example .env
# (En Linux/Mac: cp .env.example .env)
```

### 2️⃣ Ejecutar Script de Inicialización
```bash
# Windows
scripts\init_docker_db.bat

# Linux/Mac
bash scripts/init_docker_db.sh
```

### 3️⃣ Listo ✅
- **Django**: http://localhost:8000
- **PgAdmin**: http://localhost:5050 (admin / admin)
- **Usuario de prueba**: (ver terminal después de init)

---

## 🛠️ Desarrollo Local (Sin Docker)

### Crear Entorno Virtual
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### Instalar Dependencias
```bash
pip install -r requierements.txt
```

### Configurar BD Local (SQLite)
```bash
python manage.py migrate
python manage.py createcachetable
python create_test_user.py
python compile_translations.py
```

### Ejecutar Servidor
```bash
python manage.py runserver
# Abre http://localhost:8000
```

---

## 🐳 Docker Commands

```bash
# Levantar servicios
docker-compose up -d

# Ejecutar migraciones en contenedor
docker-compose exec web python manage.py migrate

# Crear usuario en Django shell
docker-compose exec web python manage.py shell

# Ver logs
docker-compose logs -f web    # Django
docker-compose logs -f db     # PostgreSQL

# Detener todo
docker-compose down

# Limpiar volúmenes (⚠️ BORRA DATOS)
docker-compose down -v
```

---

## 📂 Estructura del Proyecto

```
core_main_inventario/
├── empleados_mike/           # Aplicación Django (CRUD completo)
│   ├── models.py            # Modelos: Empleado, Producto, Cliente, Venta
│   ├── views.py             # Vistas (CBV)
│   ├── validadores.py       # Validación centralizada
│   ├── utils_logging.py      # Sistema de logging
│   └── Formularios/          # Forms (auth_forms.py, empleado_forms.py)
├── templates/                # Templates HTML (i18n: es/en)
├── static/                   # CSS, JS estáticos
├── locale/                   # Traducciones (.po, .mo)
├── logs/                     # Logs de errores y auditoría
├── media/                    # Archivos subidos (productos/)
│
├── .github/                  # Instrucciones para Copilot
│   ├── copilot-instructions.md
│   └── hooks/
├── docker-compose.yml        # Orquestación (PostgreSQL + Django + PgAdmin)
├── Dockerfile                # Imagen Docker de Django
├── .env.example              # Variables de entorno (copiar a .env)
├── requierements.txt         # Dependencias Python
│
├── scripts/
│   ├── init_docker_db.bat    # Win: Inicializar BD con Docker
│   ├── init_docker_db.sh     # Unix: Inicializar BD con Docker
│   └── init_db.sql           # SQL inicial (opcional)
│
├── manage.py                 # CLI de Django
├── create_test_user.py       # Script crear usuario de prueba
└── compile_translations.py   # Compilar traducciones (.po → .mo)
```

---

## ⚙️ Configuración por Variables de Entorno (.env)

### Base de Datos
```env
DB_ENGINE=postgresql           # o 'sqlite3' para desarrollo local
DB_NAME=infoga_db
DB_USER=mike
DB_PASSWORD=secret
DB_HOST=localhost              # o 'db' si usas Docker
DB_PORT=5432
```

### Django
```env
DEBUG=True                      # Cambiar a False en producción
SECRET_KEY=your-secret-key
ALLOWED_HOSTS=localhost,127.0.0.1
```

### Email (Producción)
```env
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=tu@email.com
EMAIL_HOST_PASSWORD=app-password
EMAIL_USE_TLS=True
```

---

## 🔐 Credenciales por Defecto

**PostgreSQL (Docker):**
- Usuario: `mike`
- Contraseña: `secret`
- BD: `infoga_db`

**PgAdmin:**
- Email: `admin@example.com`
- Contraseña: `admin`

**Usuario Django:** (Se crea automáticamente con `create_test_user.py`)
- Usuario: `admin`
- Contraseña: (ver terminal después de crear)

---

## 🌍 Idiomas Soportados

- **Español** (es) - Default
- **English** (en)

Cambiar idioma: Click en selector HTML en navbar.

Para agregar nuevas traducciones:
1. Editar strings en código Python con `_("texto")`
2. Editar templates con `{% trans "texto" %}`
3. Ejecutar: `python compile_translations.py`

---

## 📝 Operaciones Comunes

### Crear Migración (después de cambiar modelos)
```bash
python manage.py makemigrations
python manage.py migrate
```

### Compilar Traducciones
```bash
python compile_translations.py
```

### Ejecutar Tests
```bash
python manage.py test empleados_mike
```

### Acceder a la BD Directamente
```bash
# PostgreSQL en Docker
docker-compose exec db psql -U mike -d infoga_db

# SQLite local
sqlite3 db.sqlite3
```

### Ver Logs
```bash
# Errores
tail -f logs/errores.log

# Auditoría
tail -f logs/auditoria.log
```

---

## 🚨 Troubleshooting

| Problema | Solución |
|----------|----------|
| "pg_isready: command not found" | PostgreSQL no está en PATH. Usa Docker en su lugar. |
| "Permission denied" en script .sh | `chmod +x scripts/init_docker_db.sh` |
| Puerto 5432 ya en uso | Cambiar en `.env`: `DB_PORT=5433` |
| Puerto 8000 ya en uso | `python manage.py runserver 8001` |
| "relation does not exist" | Ejecutar migraciones: `python manage.py migrate` |
| Traducciones no cambian | Ejecutar: `python compile_translations.py` |

---

## 📚 Documentación Completa

- [.github/copilot-instructions.md](.github/copilot-instructions.md) — Convenciones de código
- [MIGRACION_SQLITE_A_POSTGRESQL.md](MIGRACION_SQLITE_A_POSTGRESQL.md) — Guía migración BD
- [CHECKLIST_FINAL_COMPLETO.md](CHECKLIST_FINAL_COMPLETO.md) — Especificación de features
- [CHECKLIST_I18N_RAPIDA.md](CHECKLIST_I18N_RAPIDA.md) — Guía traducción

---

## 🔄 Flujo típico de desarrollo

```bash
# 1. Copiar config
copy .env.example .env

# 2. Crear venv + instalar deps
python -m venv venv
venv\Scripts\activate
pip install -r requierements.txt

# 3. Migraciones
python manage.py migrate
python manage.py createcachetable

# 4. Usuario de prueba
python create_test_user.py

# 5. Compilar traducciones
python compile_translations.py

# 6. Ejecutar
python manage.py runserver

# 7. Acceder
# Abre http://localhost:8000
```

---

## 🎯 Próximos Pasos

1. **Leer convenciones de código**: [.github/copilot-instructions.md](.github/copilot-instructions.md)
2. **Crear tu primer modelo**: Ver `empleados_mike/models.py` como referencia
3. **Agregar traducciones**: [CHECKLIST_I18N_RAPIDA.md](CHECKLIST_I18N_RAPIDA.md)
4. **Desplegar**: Cambiar `DEBUG=False` y usar PostgreSQL en producción

---

## 💡 Tips

- **Hot reload**: Cambios en código se reflejan automáticamente (Django)
- **Logs automáticos**: Todo se registra en `logs/errores.log` y `logs/auditoria.log`
- **BD flexible**: Cambia entre SQLite (dev) y PostgreSQL (prod) solo cambiando `.env`
- **Editor**: VS Code recomendado (carga instrucciones automáticamente)

---

**¿Preguntas?** Ver documentación en [MIGRACION_SQLITE_A_POSTGRESQL.md](MIGRACION_SQLITE_A_POSTGRESQL.md) o revisar logs en carpeta `logs/`.
