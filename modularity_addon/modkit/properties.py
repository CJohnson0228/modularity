import bpy

from .presets import MODKIT_ITEMS


class MODULARITY_PG_modkit(bpy.types.PropertyGroup):
    wall_height: bpy.props.EnumProperty(
        name="Wall Height",
        items=[
            ('3', "3m", "3m height walls"),
            ('4', "4m", "4m height walls"),
        ]
    )
    modular_setup: bpy.props.EnumProperty(
        name="Modular Setup",
        items=MODKIT_ITEMS
    )
    num_wall_segments: bpy.props.IntProperty(
        name="Number of Wall Segments",
        default=3,
        min=1,
        max=8
    )
