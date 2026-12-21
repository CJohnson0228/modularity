import bpy

from . import properties, operators, panels

classes = (
    properties.MODULARITY_PG_midpoly,
    operators.MODULARITY_OT_midpoly_apply,
    panels.MODULARITY_PT_midpoly,
)

register, unregister = bpy.utils.register_classes_factory(classes)
