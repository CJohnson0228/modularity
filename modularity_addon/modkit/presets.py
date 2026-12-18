# Modular Kit Settings

def common_parts(H):
    return {
        'floor': [
            (1.0, 1.0, -0.3), (1.0, 2.0, -0.3), (1.0, 3.0, -0.3),
            (2.0, 2.0, -0.3),
            (3.0, 2.0, -0.3), (3.0, 3.0, -0.3)
        ],
        'floor_edge':[
            (1.0, 1.0, -0.3), (2.0, 1.0, -0.3), (3.0, 1.0, -0.3)
        ],
        'ceiling': [
            (1.0, 1.0, 0.3), (1.0, 2.0, 0.3), (1.0, 3.0, 0.3),
            (2.0, 2.0, 0.3),
            (3.0, 2.0, 0.3), (3.0, 3.0, 0.3)
        ],
        'ceiling_edge': [
            (1.0, 1.0, 0.3),  (2.0, 1.0, 0.3), (3.0, 1.0, 0.3)
        ],
        'trimSheet_LP': [
            (3.0, 3.0, 0.0)
        ],
    }

KITS = {
    "STANDARD": {
        "label": "Standard",
        "description": "Modular Set with full height wall segments",
        "meshlist": lambda H, segments: {
            'wall': [
                (1.0, 0.5, H), (2.0, 0.5, H), (H, 0.5, H)
            ],
            'corner': [
                (1.0, 1.0, H), (2.0, 2.0, H)
            ],
            'column': [
                (1.0, 1.0, H)
            ],
        },
    },
    "VERTICAL": {
        "label": "Vertical",
        "description": "Modular Set with segmented walls in (top, middle, bottom) segments",
        "meshlist": lambda H, segments: {
            'wall_top': [
                (1.0, 0.5, 1.0), (2.0, 0.5, 1.0), (H, 0.5, 1.0)],
            'wall_middle': [
                (1.0, 0.5, H-2.0), (2.0, 0.5, H-2.0), (H, 0.5, H-2.0),],
            'wall_bottom': [
                (1.0, 0.5, 1.0), (2.0, 0.5, 1.0), (H, 0.5, 1.0)],
            'column': [(1.0, 1.0, H)],
        },
    },
    "UNIVERSAL": {
        "label": "Universal",
        "description": "Modular Set with segmented walls of equal interchangable height",
        "meshlist": lambda H, segments:{
            'wall_segment': [(1.0, 0.5, 1.0), (2.0, 0.5, 1.0), (H, 0.5, 1.0)] * segments,
            'column': [(1.0, 1.0, H)],
        },
    },
}

def modkit_items(self, context):
    return [(key, kit["label"], kit["description"]) for key, kit in KITS.items()]

def resolve(dims, height):
    return tuple(height if v == H else v for v in dims)

def build_meshlist(kit_key, height, segments):
    return {
        **common_parts(height),
        **KITS[kit_key]["meshlist"](height, segments),
    }