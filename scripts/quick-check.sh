#!/bin/bash
# Script de verificación rápida - Windows y Unix/Linux

echo ""
echo "=========================================="
echo "  VERIFICACION RAPIDA DEL PROYECTO"
echo "=========================================="
echo ""

# Verificar Python
if command -v python &> /dev/null; then
    PYTHON_VERSION=$(python --version 2>&1)
    echo "✓ Python: $PYTHON_VERSION"
else
    echo "✗ Python no encontrado"
fi

# Verificar Docker
if command -v docker &> /dev/null; then
    DOCKER_VERSION=$(docker --version 2>&1)
    echo "✓ Docker: $DOCKER_VERSION"
else
    echo "⚠ Docker no encontrado (necesario para opción Docker+PostgreSQL)"
fi

# Verificar Docker Compose
if command -v docker-compose &> /dev/null; then
    DC_VERSION=$(docker-compose --version 2>&1)
    echo "✓ Docker Compose: $DC_VERSION"
else
    echo "⚠ Docker Compose no encontrado"
fi

echo ""
echo "📁 Archivos críticos:"
[ -f ".env.example" ] && echo "  ✓ .env.example" || echo "  ✗ .env.example (FALTA)"
[ -f "docker-compose.yml" ] && echo "  ✓ docker-compose.yml" || echo "  ✗ docker-compose.yml (FALTA)"
[ -f "Dockerfile" ] && echo "  ✓ Dockerfile" || echo "  ✗ Dockerfile (FALTA)"
[ -f "requierements.txt" ] && echo "  ✓ requierements.txt" || echo "  ✗ requierements.txt (FALTA)"
[ -f "QUICKSTART.md" ] && echo "  ✓ QUICKSTART.md" || echo "  ✗ QUICKSTART.md (FALTA)"
[ -f "MIGRACION_SQLITE_A_POSTGRESQL.md" ] && echo "  ✓ MIGRACION_SQLITE_A_POSTGRESQL.md" || echo "  ✗ MIGRACION_SQLITE_A_POSTGRESQL.md (FALTA)"

echo ""
echo "=========================================="
echo "  PROXIMO PASO: Leer QUICKSTART.md"
echo "=========================================="
echo ""
