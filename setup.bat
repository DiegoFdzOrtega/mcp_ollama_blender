@echo off
REM Setup script para MCP Ollama Blender (Windows)
REM Prepara el entorno e instala dependencias

echo.
echo 🚀 Setup MCP Ollama Blender
echo ================================
echo.

REM 1. Verificar Python
echo 1️⃣  Verificando Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo ✗ Python no está instalado
    echo   Descargalo de: https://www.python.org
    pause
    exit /b 1
)
for /f "tokens=*" %%i in ('python --version') do set PYTHON_VERSION=%%i
echo ✓ Python encontrado: %PYTHON_VERSION%

REM 2. Crear entorno virtual
echo.
echo 2️⃣  Configurando entorno virtual...
if not exist "venv" (
    python -m venv venv
    echo ✓ Entorno virtual creado
) else (
    echo ⚠ Entorno virtual ya existe
)

REM 3. Activar entorno virtual
echo.
echo 3️⃣  Activando entorno...
call venv\Scripts\activate.bat
echo ✓ Entorno activado

REM 4. Instalar dependencias
echo.
echo 4️⃣  Instalando dependencias...
pip install -q requests
echo ✓ Dependencias instaladas

REM 5. Verificar Ollama
echo.
echo 5️⃣  Verificando Ollama...
where ollama >nul 2>&1
if errorlevel 1 (
    echo ⚠ Ollama no está instalado
    echo   Descargalo de: https://ollama.com
    echo   Después ejecuta: ollama pull qwen2.5:3b-instruct
) else (
    echo ✓ Ollama está instalado
)

REM 6. Instrucciones finales
echo.
echo ================================
echo ✓ Setup completado
echo.
echo Próximos pasos:
echo.
echo 1️⃣  Inicia Ollama en otra terminal:
echo    ollama run qwen2.5:3b-instruct
echo.
echo 2️⃣  Ejecuta el script de prueba:
echo    python ollama_blender_integration.py
echo.
echo 3️⃣  O instala el addon en Blender:
echo    - Copia ollama_addon.py a %%APPDATA%%\Blender\Foundation\Blender\VERSION\scripts\addons\
echo    - Reinicia Blender y actívalo en Preferences ^> Add-ons
echo.
pause
