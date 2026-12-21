import bpy

from . import properties, operators, panels

classes = (
    properties.MODULARITY_PG_engine,
    operators.MODULARITY_OT_engine_apply,
    operators.MODULARITY_OT_engine_export,
    panels.MODULARITY_PT_engine,
)

register, unregister = bpy.utils.register_classes_factory(classes)
