#!/bin/bash
# Script para inicializar la base de datos PostgreSQL con Docker

# ========== PASO 1: Levantar contenedores ==========
echo "🚀 Levantando PostgreSQL con Docker..."
docker-compose up -d db

echo "⏳ Esperando a que PostgreSQL esté listo..."
sleep 10

# ========== PASO 2: Ejecutar migraciones ==========
echo "📦 Ejecutando migraciones de Django..."
docker-compose exec -T web python manage.py migrate

# ========== PASO 3: Crear usuario de prueba ==========
echo "👤 Creando usuario de prueba..."
docker-compose exec -T web python create_test_user.py

# ========== PASO 4: Compilar traducciones ==========
echo "🌍 Compilando traducciones..."
docker-compose exec -T web python compile_translations.py

# ========== PASO 5: Crear caché tabla ==========
echo "💾 Creando tabla de caché..."
docker-compose exec -T web python manage.py createcachetable

echo "✅ ¡Base de datos inicializada correctamente!"
echo ""
echo "🌐 Django está disponible en: http://localhost:8000"
echo "📊 PgAdmin está disponible en: http://localhost:5050"
echo ""
echo "Para detener los servicios: docker-compose down"
