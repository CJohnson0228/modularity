import bpy
from pathlib import Path

from .presets import ENGINES, FBX_COMMON


class MODULARITY_OT_engine_apply(bpy.types.Operator):
    """Apply units, bake and export settings for the chosen engine"""
    bl_idname = 'modularity.engine_apply'
    bl_label = "Apply Engine Settings"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        scene = context.scene
        settings = scene.modularity.engine
        engine = ENGINES[settings.target]

        # set scene units settings
        us = scene.unit_settings
        us.system, us.scale_length, us.length_unit = 'METRIC', 1.0, 'METERS'

        # set normal baking settings
        bake = scene.render.bake
        bake.normal_r, bake.normal_g, bake.normal_b = engine['bake_normal']

        # 'Standard' shows texture colors like painter and some game engines do;
        # the default AgX shifts hues, which misleads when authoring albedo.
        scene.view_settings.view_transform = 'Standard'
        scene.view_settings.look = 'None'

        write_fbx_presets()
        self.report({'INFO'}, f"{settings.target} settings applied")
        return {'FINISHED'}


def write_fbx_presets():
    # Write 'Modularity UE5' / 'Modularity Unity' presets for file > Export > FBX.
    folder = Path(bpy.utils.user_resource(
        'SCRIPTS', path='presets/operator/export_scene.fbx', created=True
    ))
    for name, engine in ENGINES.items():
        lines = ['import bpy', 'op = bpy.context.active_operator', '']
        for key, value in {**FBX_COMMON, **engine['fbx']}.items():
            lines.append(f'op.{key} = {value!r}')
        (folder / f"Modularity {name}.py").write_text('\n'.join(lines) + '\n')


class MODULARITY_OT_engine_export(bpy.types.Operator):
    """Export selected meshes using Engine specific settings"""
    bl_idname = 'modularity.engine_export'
    bl_label = "Export Selected (one FBX each)"
    bl_options = {'REGISTER'}

    @classmethod
    def poll(cls, context):
        return context.mode == 'OBJECT' and context.selected_objects

    def execute(self, context):
        settings = context.scene.modularity.engine

        if settings.export_dir.startswith("//") and not bpy.data.filepath:
            self.report({'ERROR'}, "Save the .blend file first, or choose an absolute export folder")
            return {'CANCELLED'}

        out = Path(bpy.path.abspath(settings.export_dir))
        out.mkdir(parents=True, exist_ok=True)
        fbx_settings = {**FBX_COMMON, **ENGINES[settings.target]['fbx']}

        chosen = [o for o in context.selected_objects if o.parent is None]
        exported = []
        for obj in chosen:
            # Temporarily move obj to world origin for export
            # then moves back to original location
            saved_loc = obj.location.copy()
            bpy.ops.object.select_all(action='DESELECT')
            obj.select_set(True)
            for child in obj.children_recursive:
                child.select_set(True)
            obj.location = (0.0, 0.0, 0.0)
            try:
                path = out / f"{bpy.path.clean_name(obj.name)}.fbx"
                bpy.ops.export_scene.fbx(filepath=str(path), **fbx_settings)
                exported.append(path.name)
            finally:
                obj.location = saved_loc

        for obj in chosen:
            obj.select_set(True)
        self.report({'INFO'}, f"Exported {len(exported)} FBX to {out}")
        return {'FINISHED'}
