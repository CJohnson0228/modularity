import bpy


class MODULARITY_PT_modkit(bpy.types.Panel):
    bl_label = "Modular Kit Generator"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Modularity"

    def draw(self, context):
        layout = self.layout
        settings = context.scene.modularity.modkit

        box = layout.box()
        box.label(text="Modular Kit Type", icon='DUPLICATE')
        box.prop(settings, 'modular_setup', expand=True)

        box = layout.box()
        box.label(text="Wall Height", icon='SCENE_DATA')
        box.prop(settings, 'wall_height', expand=True)

        if settings.modular_setup == 'UNIVERSAL':
            box = layout.box()
            box.label(text="Wall Segments", icon='MOD_EDGESPLIT')
            box.prop(settings, 'num_wall_segments')

        box = layout.box()
        box.label(text="Operations", icon='STATUS_INFO_FILLED')
        box.operator('modularity.modkit_generate', text="Generate Kit", icon='MOD_BUILD')
        box.operator('modularity.modkit_layout', text="Layout kit for Modelling", icon='MOD_ARRAY')
