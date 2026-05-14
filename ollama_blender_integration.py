#!/usr/bin/env python3
"""
MCP Ollama Blender Integration
Script para conectar Blender con Ollama local mediante API REST.
"""

import requests
import json
import sys
from typing import Optional
from dataclasses import dataclass

# Configuración
OLLAMA_URL = "http://localhost:11434/api/generate"
DEFAULT_MODEL = "qwen2.5:3b-instruct"
REQUEST_TIMEOUT = 60

@dataclass
class BlenderAsset:
    """Representa un asset de Blender"""
    name: str
    type: str  # mesh, material, light, camera, etc.
    description: str = ""

class OllamaBlenderBridge:
    """Puente entre Ollama y Blender"""
    
    def __init__(self, model: str = DEFAULT_MODEL):
        self.model = model
        self.model_available = self._check_model()
    
    def _check_model(self) -> bool:
        """Verifica si el modelo está disponible en Ollama"""
        try:
            response = requests.get(
                "http://localhost:11434/api/tags",
                timeout=5
            )
            if response.status_code == 200:
                models = response.json().get("models", [])
                return any(m["name"].startswith(self.model.split(":")[0]) for m in models)
            return False
        except requests.exceptions.ConnectionError:
            print("❌ Error: Ollama no está ejecutándose en http://localhost:11434")
            return False
        except Exception as e:
            print(f"⚠️ Error al verificar modelo: {e}")
            return False
    
    def generate(self, prompt: str, context: str = "") -> Optional[str]:
        """Genera texto usando Ollama"""
        if not self.model_available:
            print(f"❌ Modelo '{self.model}' no disponible. Instálalo con:")
            print(f"   ollama pull {self.model}")
            return None
        
        full_prompt = f"{context}\n\n{prompt}" if context else prompt
        
        try:
            payload = {
                "model": self.model,
                "prompt": full_prompt,
                "stream": False,
                "temperature": 0.7,
            }
            
            response = requests.post(
                OLLAMA_URL,
                json=payload,
                timeout=REQUEST_TIMEOUT
            )
            
            if response.status_code == 200:
                return response.json().get("response", "").strip()
            else:
                print(f"❌ Error {response.status_code}: {response.text}")
                return None
                
        except requests.exceptions.Timeout:
            print("❌ Timeout: Ollama tardó demasiado en responder")
            return None
        except requests.exceptions.ConnectionError:
            print("❌ Error de conexión: ¿Está Ollama ejecutándose?")
            return None
        except Exception as e:
            print(f"❌ Error: {e}")
            return None
    
    def generate_material_properties(self, material_name: str) -> dict:
        """Genera propiedades de material usando IA"""
        prompt = f"""
Genera propiedades realistas para un material Blender llamado '{material_name}'.
Responde en JSON con estas claves:
- color: [R, G, B] (valores 0-1)
- roughness: valor 0-1
- metallic: valor 0-1
- emission_strength: valor 0-1
- description: descripción breve

Solo responde con JSON válido, sin explicaciones.
"""
        response = self.generate(prompt)
        if response:
            try:
                # Intenta extraer JSON de la respuesta
                start = response.find('{')
                end = response.rfind('}') + 1
                if start >= 0 and end > start:
                    return json.loads(response[start:end])
            except json.JSONDecodeError:
                print("⚠️ No se pudo parsear la respuesta como JSON")
        return {}
    
    def generate_object_description(self, object_name: str, object_type: str) -> str:
        """Genera descripción detallada de un objeto"""
        prompt = f"""
Crea una descripción breve (máx 2 líneas) para un objeto Blender:
- Nombre: {object_name}
- Tipo: {object_type}

Sé conciso y específico.
"""
        return self.generate(prompt) or f"Objeto {object_type}: {object_name}"
    
    def generate_scene_layout_tips(self, scene_name: str, objects: list) -> str:
        """Sugiere mejoras de composición para la escena"""
        objects_text = ", ".join(objects)
        prompt = f"""
Eres un compositor 3D experto. Analiza esta escena Blender:
- Nombre: {scene_name}
- Objetos: {objects_text}

Da 3 consejos breves sobre iluminación, posición de cámaras o composición.
"""
        return self.generate(prompt) or "Consulta con un compositor 3D profesional."
    
    def generate_script_code(self, task: str) -> str:
        """Genera código Python para Blender"""
        prompt = f"""
Genera código Python para Blender que haga lo siguiente:
{task}

Usa la API de Blender (bpy). El código debe ser funcional y comentado.
"""
        return self.generate(prompt) or "# No se pudo generar el código"


def main():
    """Función principal para probar la integración"""
    print("🎨 MCP Ollama Blender Integration")
    print("=" * 50)
    
    # Inicializa el bridge
    bridge = OllamaBlenderBridge()
    
    if not bridge.model_available:
        print("\n⚠️ Por favor, asegúrate de que Ollama esté ejecutándose")
        print(f"   Instala el modelo con: ollama pull {DEFAULT_MODEL}")
        sys.exit(1)
    
    print(f"✅ Modelo '{DEFAULT_MODEL}' disponible\n")
    
    # Test 1: Generación simple
    print("📝 Test 1: Generación de descripción")
    print("-" * 50)
    desc = bridge.generate_object_description("Mesa_Madera", "mesh")
    print(f"Descripción: {desc}\n")
    
    # Test 2: Propiedades de material
    print("🎨 Test 2: Propiedades de material")
    print("-" * 50)
    material_props = bridge.generate_material_properties("Roble_Oscuro")
    if material_props:
        print("Propiedades generadas:")
        print(json.dumps(material_props, indent=2, ensure_ascii=False))
    else:
        print("No se pudieron generar propiedades")
    print()
    
    # Test 3: Tips de composición
    print("🎬 Test 3: Tips de composición de escena")
    print("-" * 50)
    tips = bridge.generate_scene_layout_tips(
        "Sala_Estar",
        ["Sofá", "Lámpara", "Ventana", "Alfombra"]
    )
    print(f"Tips:\n{tips}\n")
    
    # Test 4: Generación de script
    print("⚙️ Test 4: Generación de script Python")
    print("-" * 50)
    script = bridge.generate_script_code(
        "Crear un cubo en el origen y rotarlo 45 grados en Z"
    )
    print(f"Script:\n{script}\n")
    
    print("=" * 50)
    print("✅ Todos los tests completados")


if __name__ == "__main__":
    main()
