#!/bin/bash
# Script de validación del proyecto - Verifica que todo esté configurado correctamente

set -e

echo "=========================================="
echo "🔍 VALIDACIÓN DEL PROYECTO - CORE MAIN INVENTARIO"
echo "=========================================="
echo ""

# Colores
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Función para verificar archivo
check_file() {
    if [ -f "$1" ]; then
        echo -e "${GREEN}✓${NC} $1"
    else
        echo -e "${RED}✗${NC} $1 (FALTA)"
        exit 1
    fi
}

# Función para verificar carpeta
check_dir() {
    if [ -d "$1" ]; then
        echo -e "${GREEN}✓${NC} $1/"
    else
        echo -e "${RED}✗${NC} $1/ (FALTA)"
        exit 1
    fi
}

echo "📁 Verificando estructura de carpetas..."
check_dir "empleados_mike"
check_dir "templates"
check_dir "static"
check_dir "locale"
check_dir "scripts"
check_dir ".github"
echo ""

echo "📄 Verificando archivos principales..."
check_file "manage.py"
check_file "docker-compose.yml"
check_file "Dockerfile"
check_file "requierements.txt"
check_file ".env.example"
check_file "core_main_inventario/settings.py"
check_file "empleados_mike/models.py"
check_file "empleados_mike/views.py"
check_file "empleados_mike/validadores.py"
check_file "empleados_mike/utils_logging.py"
echo ""

echo "📚 Verificando documentación..."
check_file ".github/copilot-instructions.md"
check_file "QUICKSTART.md"
check_file "MIGRACION_SQLITE_A_POSTGRESQL.md"
check_file "CHECKLIST_FINAL_COMPLETO.md"
check_file "CHECKLIST_I18N_RAPIDA.md"
echo ""

echo "🔧 Verificando scripts..."
check_file "scripts/init_docker_db.bat"
check_file "scripts/init_docker_db.sh"
check_file "create_test_user.py"
check_file "compile_translations.py"
echo ""

echo "🌐 Verificando i18n..."
check_dir "locale/es/LC_MESSAGES"
check_dir "locale/en/LC_MESSAGES"
echo ""

echo "🐳 Verificando configuración Docker..."
check_file ".github/hooks/translations.json"
check_file ".github/hooks/auto-compile-translations.py"
echo ""

echo "=========================================="
echo -e "${GREEN}✅ VALIDACIÓN COMPLETADA - TODO ESTÁ BIEN${NC}"
echo "=========================================="
echo ""
echo "📍 Próximo paso:"
echo "  1. Copiar .env.example a .env"
echo "  2. Ejecutar: scripts/init_docker_db.sh (Linux/Mac) o scripts/init_docker_db.bat (Windows)"
echo "  3. Acceder a http://localhost:8000"
echo ""
