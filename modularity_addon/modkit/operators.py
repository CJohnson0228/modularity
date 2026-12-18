import bpy

from ..core.generate_mesh import generate_box, generate_plane
from ..core.naming import build_name
from .presets import build_meshlist

class MODULARITY_OT_modkit_generate(bpy.types.Operator):
    bl_idname = "modularity.modkit_generate"
    bl_label = "Generate Modular Kit"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        # generate modular assets and lay them out
        settings = context.scene.modularity.modkit
        letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        counts = {}

        meshlist = build_meshlist(settings.modular_setup, float(settings.wall_height), settings.num_wall_segments)

        for part, dims_list in meshlist.items():
            for x, y, z in dims_list:
                if part == "wall_segment":
                    counts[(x, y)] = counts.get((x, y), 0) + 1
                    letter = letters[counts[(x, y)] - 1]
                    name = build_name(f"{part}_{letter}", x, y, z)
                else :
                    name = build_name(part, x, y, z)
                if name in bpy.data.objects:
                    continue
                if z == 0:
                    generate_plane(name, x, y)
                else :
                    generate_box(name, x, y, z)


        return {'FINISHED'}