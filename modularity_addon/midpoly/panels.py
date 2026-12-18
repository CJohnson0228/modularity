import bpy

class MODULARITY_PT_midpoly(bpy.types.Panel):
    bl_label = "Mid-Poly Setup"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Modularity"
    bl_options = {'DEFAULT_CLOSED'}

    def draw(self, context):
        layout = self.layout
        settings = context.scene.modularity.midpoly

        row = layout.row()
        row.alignment = 'CENTER'
        row.label(text='Bevel Modifier')
        layout.prop(settings, "bevel_width")
        layout.separator(type="LINE")
        row = layout.row()
        row.alignment = 'CENTER'
        row.label(text="Weighted Normals")
        row = layout.row(align=True)
        row.prop(settings, "use_keep_sharp")
        row.prop(settings, "use_face_influence")
        layout.separator(type="LINE")
        layout.operator("modularity.midpoly_apply", text="Apply Mid-poly Modifiers", icon="STATUS_INFO_FILLED")