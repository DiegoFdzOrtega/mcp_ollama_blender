# MCP Ollama Blender Integration

Solución completa para integrar **Ollama** (IA local) con **Blender** mediante scripts y addons. Automatiza generación de materiales, descripciones, scripts y exportación de modelos 3D.

## Archivos del Proyecto

### Archivos Blender
- `001-IA local desde Blender.blend` - Archivo principal de Blender
- `001-IA local desde Blender.blend1` - Backup automático

### Scripts Python
- `ollama_blender_integration.py` - CLI para conectar Blender con Ollama
- `ollama_addon.py` - Addon de Blender (integración dentro de Blender)
- `exporter.py` - Exportador automático a GLB/GLTF

### Setup
- `setup.sh` - Script de instalación para Linux/Mac
- `setup.bat` - Script de instalación para Windows
- `requirements.txt` - Dependencias de Python

---

## Quick Start

### Opción 1: Instalación Automática (Recomendado)

#### Windows
```bash
setup.bat
```

#### Linux/Mac
```bash
chmod +x setup.sh
./setup.sh
```

### Opción 2: Instalación Manual

1. **Instalar Ollama**
   ```bash
   # Descarga desde https://ollama.com
   ollama pull qwen2.5:3b-instruct
   ```

2. **Crear entorno virtual**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   venv\Scripts\activate     # Windows
   ```

3. **Instalar dependencias**
   ```bash
   pip install requests
   ```

---

## Uso

### 1. Ejecutar Ollama (en una terminal)
```bash
ollama run qwen2.5:3b-instruct
```

### 2. Usar el Script de Integración (CLI)

Genera descripciones, materiales y scripts automáticamente:

```bash
python ollama_blender_integration.py
```

### 3. Instalar Addon en Blender

1. Copia `ollama_addon.py` a:
   - **Windows**: `%APPDATA%\Blender\Foundation\Blender\4.0\scripts\addons\`
   - **Linux**: `~/.config/blender/4.0/scripts/addons/`
   - **Mac**: `/Applications/Blender.app/Contents/Resources/4.0/scripts/addons/`

2. Abre Blender y ve a **Edit > Preferences > Add-ons**

3. Busca "Ollama" y actívalo

4. Accede desde **View3D > Sidebar > Ollama** (pestaña "Ollama")

### 4. Exportar Modelos Automáticamente

Desde la consola de Blender:
```python
exec(open("exporter.py").read())
```

O desde línea de comandos:
```bash
blender -b archivo.blend --python exporter.py
```

---

## Características

### Script de Integración (`ollama_blender_integration.py`)
- Generación de descripciones de objetos
- Generación de propiedades de materiales (color, roughness, metallic)
- Sugerencias de composición de escenas
- Generación de scripts Python para Blender
- Manejo de errores y timeouts

### Addon de Blender (`ollama_addon.py`)
- Panel integrado en Blender (View3D)
- Generar descripción para objeto seleccionado
- Generar propiedades de material automáticamente
- Indicador de estado de conexión
- Interfaz limpia y amigable

### Exportador (`exporter.py`)
- Exportación a GLB/GLTF
- Soporte para mallas, armaduras, luces y cámaras
- Exportación de texturas y materiales
- Exportación de animaciones
- Exportación individual o de escena completa

---

## Configuración Avanzada

### Cambiar modelo de Ollama

Edita cualquier archivo y cambia:
```python
OLLAMA_MODEL = "qwen2.5:3b-instruct"
```

Por otro disponible en tu instalación de Ollama.

---

## Ejemplos de Uso

### Generar descripción de objeto
```python
from ollama_blender_integration import OllamaBlenderBridge

bridge = OllamaBlenderBridge()
desc = bridge.generate_object_description("Silla", "mesh")
print(desc)
```

### Generar propiedades de material
```python
props = bridge.generate_material_properties("Metal Brushed")
print(props)
```

---

## Requisitos Técnicos

- **Blender** 3.0+
- **Ollama** (desde https://ollama.com)
- **Python** 3.11+
- **Librería requests**

---

## Troubleshooting

### Error: "Ollama no está ejecutándose"
Abre otra terminal y ejecuta:
```bash
ollama run qwen2.5:3b-instruct
```

### Error: "Modelo 'qwen2.5' no disponible"
Descarga el modelo:
```bash
ollama pull qwen2.5:3b-instruct
```

### El addon no aparece en Blender
1. Asegúrate de copiar el archivo a la carpeta correcta de addons
2. Reinicia Blender
3. Ve a Preferences > Add-ons y busca "Ollama"

### Las propiedades de material no se actualizan
El objeto debe tener al menos un material asignado antes de usar la función

---

## 📚 Recursos Adicionales

- [Ollama Documentation](https://ollama.com)
- [Blender Python API](https://docs.blender.org/api/current/)
- [GLTF Specification](https://www.khronos.org/gltf/)
- [Blender Addons Guide](https://docs.blender.org/manual/en/latest/advanced/scripting/addon_tutorial.html)

---

## 📝 Posibles Mejoras Futuras

- [ ] Soporte para más formatos de exportación (USD, FBX)
- [ ] Generación de texturas con IA
- [ ] Renderizado automático con análisis IA
- [ ] Chat interactivo dentro de Blender
- [ ] Historial de cambios generados
- [ ] Integración con otros modelos de IA
- [ ] Webhook para procesamiento en tiempo real
- [ ] Base de datos de propiedades aprendidas

---

## 🎯 Casos de Uso

1. **Generación de Descripciones Automáticas** - Documentación de proyectos
2. **Automatización de Materiales** - Crear variaciones rápidamente
3. **Asistente de Composición** - Consejos para mejorar escenas
4. **Automatización de Scripts** - Generar código Python para Blender
5. **Exportación Batch** - Exportar múltiples modelos automáticamente
