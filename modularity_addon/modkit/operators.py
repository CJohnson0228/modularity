import bpy

from .presets import build_meshlist
from ..core.generate_mesh import generate_box, generate_plane
from ..core.naming import build_name


class MODULARITY_OT_modkit_generate(bpy.types.Operator):
    """Generate selected modular system blockout meshes"""
    bl_idname = 'modularity.modkit_generate'
    bl_label = "Generate Modular Kit"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        # generate modular assets and lay them out
        settings = context.scene.modularity.modkit
        collection = context.collection
        letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        counts = {}
        n = 0

        meshlist = build_meshlist(settings.modular_setup, int(settings.wall_height), settings.num_wall_segments)

        for part, dims_list in meshlist.items():
            for x, y, z in dims_list:
                if part == 'wall_segment':
                    counts[(x, y)] = counts.get((x, y), 0) + 1
                    letter = letters[counts[(x, y)] - 1]
                    name = build_name(f'{part}_{letter}', x, y, z)
                else:
                    name = build_name(part, x, y, z)
                if name in bpy.data.objects:
                    continue
                if z == 0:
                    generate_plane(name, x, y, collection)
                else:
                    generate_box(name, x, y, z, collection)
                n += 1
        self.report({'INFO'}, f"Generated {n} kit pieces")
        return {'FINISHED'}


class MODULARITY_OT_modkit_layout(bpy.types.Operator):
    """Layout generated meshes in display layout"""
    bl_idname = 'modularity.modkit_layout'
    bl_label = "Layout Kit for Modeling"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        settings = context.scene.modularity.modkit
        # get wall height for stacked wall segments
        wall_height = int(settings.wall_height)
        # 0.5m gap between meshes
        gap = 0.5
        wall_y = 0.0

        full_vertical_parts = []  # for full height parts & walls
        segmented_walls = []  # for segmented wall pieces
        floor_parts = []  # floor parts list
        ceiling_parts = []  # ceiling parts list
        misc_parts = []  # trimsheet & other misc parts

        # Grab all meshes objects from scene
        meshes = [obj for obj in context.scene.objects if obj.type == 'MESH']

        # Sort alphabetically so segments/sizes stay grouped predictably
        meshes.sort(key=lambda o: o.name)

        # Categorize pieces by name
        for obj in meshes:
            name_lower = obj.name.lower()
            if any(k in name_lower for k in ('wall_bottom', 'wall_middle', 'wall_top', 'wall_segment')):
                segmented_walls.append(obj)
            elif any(k in name_lower for k in ('column', 'corner', 'wall')):
                full_vertical_parts.append(obj)
            elif 'floor' in name_lower:
                floor_parts.append(obj)
            elif 'ceiling' in name_lower:
                ceiling_parts.append(obj)
            else:
                misc_parts.append(obj)

        # Sort full-height parts so columns and corners come before standard walls
        full_vertical_parts.sort(key=lambda o: (
            0 if 'column' in o.name.lower() else
            1 if 'corner' in o.name.lower() else 2,
            o.name
        ))

        # line up walls/columns/corners along the +X axis (at y=0, z=0)
        cursor_x = 0.0
        for obj in full_vertical_parts:
            obj.location = (cursor_x, wall_y, 0.0)
            cursor_x += obj.dimensions.x + gap

        # group segments by their X width
        if segmented_walls:
            width_groups = {}
            for obj in segmented_walls:
                w = round(obj.dimensions.x, 3)
                width_groups.setdefault(w, []).append(obj)

            for width in sorted(width_groups.keys()):
                group = width_groups[width]
                is_vertical_kit = any('wall_bottom' in o.name.lower() for o in group)

                if is_vertical_kit:
                    # force bottom->middle->top order
                    order_map = {'wall_bottom': 0, 'wall_middle': 1, 'wall_top': 2}
                    group.sort(key=lambda o: next(
                        (rank for key, rank in order_map.items() if key in o.name.lower()), 99
                    ))
                    cursor_z = 0.0
                    for obj in group:
                        obj.location = (cursor_x, wall_y, cursor_z)
                        cursor_z += obj.dimensions.z + gap
                    cursor_x += width + gap
                else:
                    # Universal kit stacks wall-segs to wall_height (3 or 4)
                    group.sort(key=lambda obj: obj.name)
                    cursor_z = 0.0
                    count_in_stack = 0
                    for obj in group:
                        if count_in_stack >= wall_height:
                            cursor_x += width + gap
                            cursor_z = 0.0
                            count_in_stack = 0

                        obj.location = (cursor_x, wall_y, cursor_z)
                        cursor_z += obj.dimensions.z + gap
                        count_in_stack += 1
                    cursor_x += width + gap

        # Layout floors in a grid from (0,-1,0) toward (10,-10,0)
        cursor_x = 0.0
        cursor_y = -1.0
        row_max_y = 0.0
        for obj in floor_parts:
            if cursor_x > 0.0 and (cursor_x + obj.dimensions.x) > 9.0:
                cursor_x = 0.0
                cursor_y -= (row_max_y + gap)
                row_max_y = 0.0

            # subtract dimensions.y so the piece extends into -Y space
            obj.location = (cursor_x, cursor_y - obj.dimensions.y, 0.0)
            cursor_x += obj.dimensions.x + gap
            row_max_y = max(row_max_y, obj.dimensions.y)

        # Layout Ceilings in a grid from (10,-1,0) toward (20,-10,0)
        cursor_x = 10.0
        cursor_y = -1.0
        row_max_y = 0.0
        for obj in ceiling_parts:
            # wrap to next row (-y) if this piece pushes past X = 19.
            if cursor_x > 10.0 and (cursor_x + obj.dimensions.x) > 19.0:
                cursor_x = 10.0
                cursor_y -= (row_max_y + gap)
                row_max_y = 0.0

            # subtract dimensions.y so the piece extends into -Y space
            obj.location = (cursor_x, cursor_y - obj.dimensions.y, 0.0)
            cursor_x += obj.dimensions.x + gap
            row_max_y = max(row_max_y, obj.dimensions.y)

        cursor_x = -gap
        for obj in misc_parts:
            cursor_x -= obj.dimensions.x
            obj.location = (cursor_x, 0.0, 0.0)
            cursor_x -= gap
        self.report({'INFO'}, f"Kit Layout Complete.")
        return {'FINISHED'}
