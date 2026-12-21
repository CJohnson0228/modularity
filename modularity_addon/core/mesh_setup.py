import bpy


def apply_midpoly_workflow(obj, settings):
    # mesh objects shaded smooth
    for poly in obj.data.polygons:
        poly.use_smooth = True
    obj.data.update()

    # add slight bevel to mesh
    bevel = obj.modifiers.get("MP_Bevel") or obj.modifiers.new(
        name="MP_Bevel",
        type='BEVEL'
    )
    bevel.width = settings.bevel_width
    bevel.segments = settings.bevel_segments

    # add weighted normals to mesh
    wn = obj.modifiers.get("MP_Weighted_Normals") or obj.modifiers.new(
        name="MP_Weighted_Normals",
        type='WEIGHTED_NORMAL'
    )
    wn.keep_sharp = settings.use_keep_sharp
    wn.use_face_influence = settings.use_face_influence
