"""
Addon de Blender para integrar Ollama
Permite generar descripciones, materiales y scripts desde dentro de Blender.

INSTALACIÓN:
1. Copia este archivo a: ~/.config/blender/{version}/scripts/addons/
2. Abre Blender y ve a Edit > Preferences > Add-ons
3. Busca "Ollama" y actívalo
"""

bl_info = {
    "name": "Ollama AI Integration",
    "blender": (3, 0, 0),
    "version": (1, 0, 0),
    "location": "View3D > Sidebar > Ollama",
    "description": "Integración con Ollama para generar descripciones, materiales y scripts",
    "author": "Diego",
    "doc_url": "https://github.com",
    "category": "Development",
}

import bpy
import requests
import json
from bpy.props import StringProperty, EnumProperty
from bpy.types import Panel, Operator

# Configuración
OLLAMA_API = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "qwen2.5:3b-instruct"


class OllamaAPIClient:
    """Cliente para llamadas a Ollama API"""
    
    @staticmethod
    def is_available() -> bool:
        """Comprueba si Ollama está disponible"""
        try:
            response = requests.get(
                "http://localhost:11434/api/tags",
                timeout=2
            )
            return response.status_code == 200
        except:
            return False
    
    @staticmethod
    def generate(prompt: str) -> str:
        """Genera texto con Ollama"""
        try:
            payload = {
                "model": OLLAMA_MODEL,
                "prompt": prompt,
                "stream": False,
                "temperature": 0.7,
            }
            response = requests.post(
                OLLAMA_API,
                json=payload,
                timeout=30
            )
            if response.status_code == 200:
                return response.json().get("response", "").strip()
        except Exception as e:
            print(f"Error: {e}")
        return ""


class OLLAMA_OT_generate_description(Operator):
    """Genera descripción para el objeto seleccionado"""
    bl_idname = "ollama.generate_description"
    bl_label = "Generate Description"
    bl_description = "Genera descripción IA para objeto seleccionado"
    
    def execute(self, context):
        obj = context.active_object
        if not obj:
            self.report({'ERROR'}, "Selecciona un objeto primero")
            return {'FINISHED'}
        
        if not OllamaAPIClient.is_available():
            self.report({'ERROR'}, "Ollama no está disponible")
            return {'FINISHED'}
        
        prompt = f"Crea una descripción breve (1 línea) para un objeto 3D tipo {obj.type} llamado {obj.name}"
        description = OllamaAPIClient.generate(prompt)
        
        if description:
            obj["ollama_description"] = description
            self.report({'INFO'}, f"Descripción: {description}")
        
        return {'FINISHED'}


class OLLAMA_OT_generate_material(Operator):
    """Genera propiedades de material con IA"""
    bl_idname = "ollama.generate_material"
    bl_label = "Generate Material Properties"
    bl_description = "Genera propiedades de material realistas"
    
    def execute(self, context):
        obj = context.active_object
        if not obj or not obj.data.materials:
            self.report({'ERROR'}, "Selecciona un objeto con material")
            return {'FINISHED'}
        
        if not OllamaAPIClient.is_available():
            self.report({'ERROR'}, "Ollama no está disponible")
            return {'FINISHED'}
        
        material = obj.data.materials[0]
        prompt = f"""
Para un material Blender llamado '{material.name}', 
genera valores realistas en JSON para:
- roughness: 0-1
- metallic: 0-1
- description: una palabra

Solo responde con JSON.
"""
        
        response = OllamaAPIClient.generate(prompt)
        if response:
            try:
                props = json.loads(response)
                if "roughness" in props:
                    material.roughness = float(props["roughness"])
                if "metallic" in props:
                    material.metallic = float(props["metallic"])
                
                self.report({'INFO'}, f"Material actualizado: {response}")
            except:
                self.report({'WARNING'}, "No se pudo parsear la respuesta")
        
        return {'FINISHED'}


class OLLAMA_PT_panel(Panel):
    """Panel principal de Ollama en Blender"""
    bl_label = "Ollama AI"
    bl_idname = "OLLAMA_PT_panel"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Ollama"
    
    def draw(self, context):
        layout = self.layout
        
        # Estado de Ollama
        is_available = OllamaAPIClient.is_available()
        status = "✅ Conectado" if is_available else "❌ Desconectado"
        
        layout.label(text=f"Estado: {status}")
        
        if not is_available:
            layout.label(text="Asegúrate de que Ollama está ejecutándose")
            layout.operator("wm.url_open", 
                          text="Instalar Ollama",
                          icon='HELP').url = "https://ollama.com"
        else:
            # Botones de funcionalidad
            layout.label(text="Herramientas:", icon='TOOLS')
            
            layout.operator(
                OLLAMA_OT_generate_description.bl_idname,
                text="📝 Generar Descripción",
                icon='TEXT'
            )
            
            layout.operator(
                OLLAMA_OT_generate_material.bl_idname,
                text="🎨 Generar Material",
                icon='MATERIAL'
            )
            
            layout.label(text="Modelo: " + OLLAMA_MODEL)


# Registro de clases
classes = (
    OLLAMA_OT_generate_description,
    OLLAMA_OT_generate_material,
    OLLAMA_PT_panel,
)


def register():
    for cls in classes:
        bpy.utils.register_class(cls)


def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)


if __name__ == "__main__":
    register()
