import bpy

from . import properties, operators, panels

classes = (
    properties.MODULARITY_PG_modkit,
    operators.MODULARITY_OT_modkit_generate,
    operators.MODULARITY_OT_modkit_layout,
    panels.MODULARITY_PT_modkit,
)

register, unregister = bpy.utils.register_classes_factory(classes)
