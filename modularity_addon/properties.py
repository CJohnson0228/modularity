import bpy
from .engine.properties import MODULARITY_PG_engine
from .midpoly.properties import MODULARITY_PG_midpoly
from .modkit.properties import MODULARITY_PG_modkit

class MODULARITY_PG_root(bpy.types.PropertyGroup):
    engine: bpy.props.PointerProperty(type=MODULARITY_PG_engine)
    midpoly: bpy.props.PointerProperty(type=MODULARITY_PG_midpoly)
    modkit: bpy.props.PointerProperty(type=MODULARITY_PG_modkit)

def register():
    bpy.utils.register_class(MODULARITY_PG_root)
    bpy.types.Scene.modularity = bpy.props.PointerProperty(type=MODULARITY_PG_root)

def unregister():
    del bpy.types.Scene.modularity
    bpy.utils.unregister_class(MODULARITY_PG_root)
    