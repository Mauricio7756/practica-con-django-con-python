# 🗄️ Migración de SQLite a PostgreSQL

## Resumen

Este documento explica cómo migrar tu base de datos de **SQLite** (desarrollo local) a **PostgreSQL** (producción con Docker).

---

## ⚡ Opción Rápida - PostgreSQL con Docker (RECOMENDADO)

Si tienes Docker instalado, esta es la forma más rápida:

### Paso 1: Configurar Variables de Entorno

Copia `.env.example` a `.env` y establece:

```bash
DB_ENGINE=postgresql
DB_NAME=infoga_db
DB_USER=mike
DB_PASSWORD=secret
DB_HOST=db          # Si usas Docker, mantén 'db'
DB_PORT=5432
```

### Paso 2: Levantar PostgreSQL con Docker

```bash
# En Windows
scripts\init_docker_db.bat

# En Linux/Mac
bash scripts/init_docker_db.sh
```

Esto automáticamente:
✅ Levanta PostgreSQL
✅ Ejecuta migraciones
✅ Crea usuario de prueba
✅ Compila traducciones
✅ Crea tabla de caché

**Listo.** Django estará en http://localhost:8000 y PgAdmin en http://localhost:5050

---

## 🔧 Opción Manual - PostgreSQL Local

Si prefieres instalar PostgreSQL localmente sin Docker:

### Paso 1: Instalar PostgreSQL

**Windows:**
- Descarga desde https://www.postgresql.org/download/windows/
- Durante instalación, memoriza la contraseña de usuario `postgres`

**Mac:**
```bash
brew install postgresql
brew services start postgresql
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install postgresql postgresql-contrib
sudo systemctl start postgresql
```

### Paso 2: Crear Base de Datos

```bash
# Conéctate como superusuario
psql -U postgres

# En el prompt de postgres:
CREATE DATABASE infoga_db;
CREATE USER mike WITH PASSWORD 'secret';
ALTER ROLE mike SET client_encoding TO 'utf8';
ALTER ROLE mike SET default_transaction_isolation TO 'read committed';
ALTER ROLE mike SET default_transaction_deferrable TO 'off';
ALTER ROLE mike SET default_transaction_read_only TO 'off';
\q
```

### Paso 3: Configurar Django

Copia `.env.example` a `.env`:

```env
DB_ENGINE=postgresql
DB_NAME=infoga_db
DB_USER=mike
DB_PASSWORD=secret
DB_HOST=localhost
DB_PORT=5432
```

### Paso 4: Ejecutar Migraciones

```bash
# Crear el venv si no existe
python -m venv venv

# Activar venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Instalar dependencias
pip install -r requierements.txt

# Migrar base de datos
python manage.py migrate

# Crear usuario de prueba
python create_test_user.py

# Compilar traducciones
python compile_translations.py

# Crear tabla de caché
python manage.py createcachetable

# Ejecutar servidor
python manage.py runserver
```

Abre http://localhost:8000

---

## 📊 Migrar Datos de SQLite a PostgreSQL

Si tienes datos existentes en SQLite que quieres preservar:

### Opción A: Usar Django Dump/Load (RECOMENDADO)

```bash
# Paso 1: Exportar datos desde SQLite
python manage.py dumpdata > data_backup.json

# Paso 2: Cambiar DB_ENGINE a postgresql en .env
# (ejecuta migraciones primero)
python manage.py migrate

# Paso 3: Restaurar datos en PostgreSQL
python manage.py loaddata data_backup.json
```

### Opción B: Usar pgAdmin (Visual)

1. Abre http://localhost:5050
2. Login: `admin@example.com` / `admin`
3. Crea servidor apuntando a PostgreSQL
4. Usa la interfaz para importar datos

---

## ✅ Verificar Conexión

Para verificar que Django se conecta correctamente a PostgreSQL:

```bash
python manage.py shell

# En el prompt de Python:
>>> from django.db import connection
>>> cursor = connection.cursor()
>>> cursor.execute("SELECT VERSION();")
>>> print(cursor.fetchone())
# Debería mostrar la versión de PostgreSQL
```

---

## 🚨 Troubleshooting

| Problema | Solución |
|----------|----------|
| `psycopg2` no instala | `pip install psycopg2-binary` |
| "¿Conexión rechazada en localhost:5432?" | Verifica que PostgreSQL esté corriendo: `docker-compose ps` |
| "Contraseña incorrecta" | Revisa `DB_PASSWORD` en `.env` |
| "Database infoga_db doesn't exist" | Ejecuta: `docker-compose exec db createdb -U mike infoga_db` |
| Las migraciones fallan | Asegúrate que `DB_ENGINE=postgresql` en `.env` |

---

## 📝 Referencia Rápida - Comandos Útiles

```bash
# Ver estado de contenedores
docker-compose ps

# Ver logs de PostgreSQL
docker-compose logs db

# Conectarse a PostgreSQL directamente
docker-compose exec db psql -U mike -d infoga_db

# Ejecutar comando Django en contenedor
docker-compose exec web python manage.py shell

# Detener todo
docker-compose down

# Limpiar volúmenes de datos (⚠️ BORRA TODO)
docker-compose down -v
```

---

## 🎯 Próximos Pasos

Una vez migrado a PostgreSQL:

1. ✅ Actualiza`DATABASES` para usar PostgreSQL en settings.py (YA HECHO)
2. ✅ Instala `psycopg2-binary` (YA HECHO)
3. ✅ Configura `.env` con credenciales (YA HECHO)
4. ⏳ Ejecuta migraciones: `python manage.py migrate`
5. ⏳ Prueba conexión: `python manage.py shell`

---

## 📖 Recursos

- PostgreSQL Docs: https://www.postgresql.org/docs/
- Docker Compose: https://docs.docker.com/compose/
- Django Databases: https://docs.djangoproject.com/en/4.2/ref/databases/
- PgAdmin: https://www.pgadmin.org/
