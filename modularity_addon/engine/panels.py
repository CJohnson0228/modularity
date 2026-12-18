import bpy

class MODULARITY_PT_engine(bpy.types.Panel):
    bl_label = "Engine"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Modularity"
    bl_options = {'DEFAULT_CLOSED'}

    def draw(self, context):
        layout = self.layout
        settings = context.scene.modularity.engine
        layout.prop(settings, "target", expand=True)
        layout.prop(settings, "export_dir", text="")
        layout.operator("modularity.apply_engine", icon='CHECKMARK')
