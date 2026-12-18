import bpy
from . import properties, operators, panels

classes = (
    properties.MODULARITY_PG_engine,
    operators.MODULARITY_OT_apply_engine,
    panels.MODULARITY_PT_engine,
)

register, unregister = bpy.utils.register_classes_factory(classes)