# Engine settings
ENGINES = {
    "UE5": {
        # DirectX normal maps: green channel points DOWN (Y-).
        "bake_normal": ('POS_X', 'NEG_Y', 'POS_Z'),
        "fbx": dict(
            apply_scale_options='FBX_SCALE_UNITS',   # Blender metres -> UE centimetres
            axis_forward='-Z', axis_up='Y',          # UE's FBX importer converts axes
            bake_space_transform=False,
        ),
        "notes": [
            "Normal maps: DirectX (Y-)",
            "Pack ORM: R=AO  G=Roughness  B=Metallic",
            "Name meshes SM_, collision UCX_SM_<name>_00",
        ],
    },
    "Unity": {
        # OpenGL normal maps: green channel points UP (Y+), Blender's default.
        "bake_normal": ('POS_X', 'POS_Y', 'POS_Z'),
        "fbx": dict(
            apply_scale_options='FBX_SCALE_ALL',     # keeps scale at 1 in Unity
            axis_forward='-Z', axis_up='Y',
            bake_space_transform=True,               # avoids the -90° X rotation
        ),
        "notes": [
            "Normal maps: OpenGL (Y+)",
            "URP/HDRP Lit: Metallic in R, Smoothness in A",
            "Smoothness = 1 - Roughness",
        ],
    },
}

FBX_COMMON = dict(
    use_selection=True,
    object_types={'MESH', 'ARMATURE', 'EMPTY'},
    use_mesh_modifiers=True,
    mesh_smooth_type='FACE',        # write smoothing groups (engines warn without them)
    use_tspace=True,                # tangents, so the engine matches your bake
    add_leaf_bones=False,           # no extra "_end" bones on skeletons
    bake_anim=False,
    path_mode='AUTO',
    global_scale=1.0,
    apply_unit_scale=True,
)

def engine_items(self, context):
    return [(k, k, f"{k} conventions") for k in ENGINES]
