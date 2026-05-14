#!/bin/bash
# Setup script para MCP Ollama Blender
# Prepara el entorno e instala dependencias

echo "🚀 Setup MCP Ollama Blender"
echo "================================"

# Colores
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Función para imprimir con color
print_step() {
    echo -e "${GREEN}✓${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}⚠${NC} $1"
}

print_error() {
    echo -e "${RED}✗${NC} $1"
}

# 1. Verificar Python
echo ""
echo "1️⃣  Verificando Python..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    print_step "Python encontrado: $PYTHON_VERSION"
else
    print_error "Python3 no está instalado"
    echo "   Descargalo de: https://www.python.org"
    exit 1
fi

# 2. Crear entorno virtual
echo ""
echo "2️⃣  Configurando entorno virtual..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    print_step "Entorno virtual creado"
else
    print_warning "Entorno virtual ya existe"
fi

# 3. Activar entorno virtual
echo ""
echo "3️⃣  Activando entorno..."
source venv/bin/activate 2>/dev/null || . venv/Scripts/activate 2>/dev/null
print_step "Entorno activado"

# 4. Instalar dependencias
echo ""
echo "4️⃣  Instalando dependencias..."
pip install -q requests
print_step "Dependencias instaladas"

# 5. Verificar Ollama
echo ""
echo "5️⃣  Verificando Ollama..."
if command -v ollama &> /dev/null; then
    print_step "Ollama está instalado"
else
    print_warning "Ollama no está instalado"
    echo "   Descargalo de: https://ollama.com"
    echo "   Después ejecuta: ollama pull qwen2.5:3b-instruct"
fi

# 6. Instrucciones finales
echo ""
echo "================================"
echo -e "${GREEN}✓ Setup completado${NC}"
echo ""
echo "Próximos pasos:"
echo ""
echo "1️⃣  Inicia Ollama en otra terminal:"
echo "   ollama run qwen2.5:3b-instruct"
echo ""
echo "2️⃣  Ejecuta el script de prueba:"
echo "   python ollama_blender_integration.py"
echo ""
echo "3️⃣  O instala el addon en Blender:"
echo "   - Copia ollama_addon.py a ~/.config/blender/VERSION/scripts/addons/"
echo "   - Reinicia Blender y actívalo en Preferences > Add-ons"
echo ""
