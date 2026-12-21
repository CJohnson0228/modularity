import bpy

from .presets import ENGINES


class MODULARITY_PT_engine(bpy.types.Panel):
    bl_label = "Engine"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Modularity"

    def draw(self, context):
        layout = self.layout
        settings = context.scene.modularity.engine

        box = layout.box()
        box.label(text="Engine", icon='WORLD')
        box.prop(settings, 'target', expand=True)
        box.operator('modularity.engine_apply', icon='CHECKMARK')
        col = box.column(align=True)
        for note in ENGINES[settings.target]['notes']:
            col.label(text=note, icon='DOT')

        box = layout.box()
        box.label(text="Export", icon='EXPORT')
        box.prop(settings, 'export_dir', text="")
        box.operator('modularity.engine_export', icon='MESH_CUBE')
