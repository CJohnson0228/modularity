import bpy

from ..core.mesh_setup import apply_midpoly_workflow

class MODULARITY_OT_midpoly_apply(bpy.types.Operator):
    bl_idname = "modularity.midpoly_apply"
    bl_label = "Midpoly Apply"
    bl_description = "apply mid-poly/mesh-decal modifiers on selected objects"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        settings = context.scene.modularity.midpoly

        for o in context.selected_editable_objects:
            if o.type == "MESH":
                apply_midpoly_workflow(o, settings)
        return {'FINISHED'}