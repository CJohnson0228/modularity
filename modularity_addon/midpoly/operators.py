import bpy

from ..core.mesh_setup import apply_midpoly_workflow


class MODULARITY_OT_midpoly_apply(bpy.types.Operator):
    """Apply mid-poly/mesh-decal modifiers on selected objects"""
    bl_idname = 'modularity.midpoly_apply'
    bl_label = "Mid-poly Apply"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        settings = context.scene.modularity.midpoly

        for obj in context.selected_editable_objects:
            if obj.type == 'MESH':
                apply_midpoly_workflow(obj, settings)

        self.report({'INFO'}, "Mid-poly Workflow system Applied")
        return {'FINISHED'}
