import bpy


class MODULARITY_PT_midpoly(bpy.types.Panel):
    bl_label = "Mid-poly Setup"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Modularity"

    def draw(self, context):
        layout = self.layout
        settings = context.scene.modularity.midpoly

        box = layout.box()
        box.label(text="Bevel Modifier", icon='DRIVER_ROTATIONAL_DIFFERENCE')
        box.prop(settings, 'bevel_width')
        box.prop(settings, 'bevel_segments')

        box = layout.box()
        box.label(text="Weighted Normals", icon='FACE_MAPS')
        box.prop(settings, 'use_keep_sharp')
        box.prop(settings, 'use_face_influence')

        box = layout.box()
        box.operator('modularity.midpoly_apply', text="Apply Mid-poly Modifiers", icon='STATUS_INFO_FILLED')
