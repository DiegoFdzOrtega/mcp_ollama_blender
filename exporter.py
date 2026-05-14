"""
Exportador automático de Blender a GLB
Exporta escenas de Blender automáticamente con configuración optimizada.

USO:
    blender -b archivo.blend --python exporter.py

O desde la consola de Blender:
    exec(open("exporter.py").read())
"""

import bpy
import os
from pathlib import Path

class BlenderExporter:
    """Exporta modelos de Blender a GLB/GLTF"""
    
    def __init__(self, export_format="glb"):
        self.format = export_format
        self.export_dir = Path(bpy.data.filepath).parent / "exports"
        self.export_dir.mkdir(exist_ok=True)
    
    def export_all_objects(self):
        """Exporta todos los objetos como archivos individuales"""
        print(f"\n📦 Exportando objetos a {self.format.upper()}...")
        
        count = 0
        for obj in bpy.data.objects:
            if obj.type in ['MESH', 'ARMATURE', 'EMPTY']:
                self.export_object(obj)
                count += 1
        
        print(f"✅ {count} objetos exportados")
    
    def export_object(self, obj):
        """Exporta un objeto individual"""
        # Seleccionar y hacer activo
        bpy.context.view_layer.objects.active = obj
        obj.select_set(True)
        
        # Nombre del archivo
        filename = obj.name.replace(" ", "_")
        if self.format == "glb":
            filepath = self.export_dir / f"{filename}.glb"
        else:
            filepath = self.export_dir / f"{filename}.gltf"
        
        # Opciones de exportación
        export_settings = {
            'use_selection': True,
            'use_visible': False,
            'use_renderable': True,
            'export_textures': True,
            'export_materials': True,
            'export_lights': True,
            'export_cameras': True,
            'export_apply': True,
            'export_animations': True,
        }
        
        try:
            if self.format == "glb":
                bpy.ops.export_scene.gltf(
                    filepath=str(filepath),
                    export_format='GLB',
                    **export_settings
                )
            else:
                bpy.ops.export_scene.gltf(
                    filepath=str(filepath),
                    export_format='GLTF_SEPARATE',
                    **export_settings
                )
            
            print(f"  ✓ {obj.name} → {filename}.{self.format}")
            obj.select_set(False)
            
        except Exception as e:
            print(f"  ✗ Error exportando {obj.name}: {e}")
    
    def export_scene(self, scene_name="Scene"):
        """Exporta una escena completa"""
        scene = bpy.data.scenes.get(scene_name)
        if not scene:
            print(f"❌ Escena '{scene_name}' no encontrada")
            return
        
        # Seleccionar todos los objetos visibles
        bpy.ops.object.select_all(action='SELECT')
        
        filename = scene_name.replace(" ", "_")
        if self.format == "glb":
            filepath = self.export_dir / f"{filename}.glb"
        else:
            filepath = self.export_dir / f"{filename}.gltf"
        
        print(f"\n🎬 Exportando escena '{scene_name}' a {self.format.upper()}...")
        
        try:
            if self.format == "glb":
                bpy.ops.export_scene.gltf(
                    filepath=str(filepath),
                    export_format='GLB',
                    use_selection=True,
                    export_textures=True,
                    export_materials=True,
                    export_lights=True,
                )
            else:
                bpy.ops.export_scene.gltf(
                    filepath=str(filepath),
                    export_format='GLTF_SEPARATE',
                    use_selection=True,
                    export_textures=True,
                    export_materials=True,
                )
            
            print(f"✅ Escena exportada: {filepath}")
        except Exception as e:
            print(f"❌ Error: {e}")


def main():
    """Función principal"""
    print("\n" + "="*50)
    print("🎨 Blender Exporter")
    print("="*50)
    
    # Verificar si hay archivo abierto
    if not bpy.data.filepath:
        print("❌ No hay archivo Blender abierto")
        return
    
    print(f"📁 Archivo: {bpy.data.filepath}")
    
    # Crear exportador
    exporter = BlenderExporter(export_format="glb")
    
    # Exportar escena activa
    active_scene = bpy.context.scene.name
    exporter.export_scene(active_scene)
    
    # Exportar objetos seleccionados
    if bpy.context.selected_objects:
        print(f"\n📦 Exportando {len(bpy.context.selected_objects)} objetos seleccionados...")
        for obj in bpy.context.selected_objects:
            exporter.export_object(obj)
    
    print("\n✅ Exportación completada")
    print(f"📂 Archivos guardados en: {exporter.export_dir}")


if __name__ == "__main__":
    main()
