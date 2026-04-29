@echo off
REM Script para inicializar la base de datos PostgreSQL con Docker (Windows)

setlocal enabledelayedexpansion

REM ========== PASO 1: Levantar contenedores ==========
echo.
echo ========== LEVANTANDO POSTGRESQL CON DOCKER ==========
docker-compose up -d db

echo.
echo ⏳ Esperando a que PostgreSQL esté listo... (espera 10 segundos)
timeout /t 10

REM ========== PASO 2: Ejecutar migraciones ==========
echo.
echo ========== EJECUTANDO MIGRACIONES DE DJANGO ==========
docker-compose exec -T web python manage.py migrate

REM ========== PASO 3: Crear usuario de prueba ==========
echo.
echo ========== CREANDO USUARIO DE PRUEBA ==========
docker-compose exec -T web python create_test_user.py

REM ========== PASO 4: Compilar traducciones ==========
echo.
echo ========== COMPILANDO TRADUCCIONES ==========
docker-compose exec -T web python compile_translations.py

REM ========== PASO 5: Crear tabla de caché ==========
echo.
echo ========== CREANDO TABLA DE CACHE ==========
docker-compose exec -T web python manage.py createcachetable

echo.
echo ========== INICIALIZACION COMPLETA ==========
echo.
echo Django está disponible en: http://localhost:8000
echo PgAdmin está disponible en: http://localhost:5050
echo.
echo Para detener los servicios: docker-compose down
echo.
pause
