import bpy

from .presets import ENGINE_ITEMS

class MODULARITY_PG_engine(bpy.types.PropertyGroup):
    target: bpy.props.EnumProperty(
        name="Engine",
        items=ENGINE_ITEMS
    )
    export_dir: bpy.props.StringProperty(
        name="Export Folder",
        subtype='DIR_PATH',
        default="//export/",
        options={'PATH_SUPPORTS_BLEND_RELATIVE'},
    )
