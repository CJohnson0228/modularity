import bpy

class MODULARITY_PT_modkit(bpy.types.Panel):
    bl_label = "Modular Kit Generator"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Modularity"
    bl_options = {'DEFAULT_CLOSED'}


    def draw(self, context):
        layout = self.layout
        settings = context.scene.modularity.modkit

        row = layout.row()
        row.alignment = 'CENTER'
        row.label(text="Modular Kit Type")
        layout.prop(settings, "modular_setup", expand=True)

        row = layout.row()
        row.alignment = 'CENTER'
        row.label(text="Wall Height")
        layout.prop(settings, "wall_height", expand=True)

        if settings.modular_setup == "UNIVERSAL":
            row = layout.row()
            row.alignment = 'CENTER'
            row.label(text="# Wall Segments")
            layout.prop(settings, "num_wall_segments")

        layout.separator(type="SPACE")
        layout.operator("modularity.modkit_generate", text="Generate Kit", icon="MESH_CUBE")