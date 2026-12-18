import bpy
from .presets import engine_items

class MODULARITY_PG_engine(bpy.types.PropertyGroup):
    target: bpy.props.EnumProperty(
        name="Engine",
        items=engine_items
    )
    export_dir: bpy.props.StringProperty(
        name="Export Folder",
        subtype='DIR_PATH',
        default="//export/"
    )
