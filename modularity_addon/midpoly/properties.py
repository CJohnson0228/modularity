import bpy


class MODULARITY_PG_midpoly(bpy.types.PropertyGroup):
    bevel_width: bpy.props.FloatProperty(
        name="Bevel Width",
        default=0.02,
        subtype='DISTANCE'
    )
    bevel_segments: bpy.props.IntProperty(
        name="Bevel Segments",
        default=2,
        min=1,
    )
    use_keep_sharp: bpy.props.BoolProperty(
        name="Keep Sharp",
        default=True
    )
    use_face_influence: bpy.props.BoolProperty(
        name="Face Influence",
        default=True
    )
