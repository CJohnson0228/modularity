# Modular Kit Settings

def common_parts():
    return {
        'floor': [
            (1.0, 1.0, -0.3), (1.0, 2.0, -0.3), (1.0, 3.0, -0.3),
            (2.0, 2.0, -0.3),
            (3.0, 2.0, -0.3), (3.0, 3.0, -0.3)
        ],
        'floor_edge': [
            (1.0, 1.0, -0.3), (2.0, 1.0, -0.3), (3.0, 1.0, -0.3)
        ],
        'ceiling': [
            (1.0, 1.0, 0.3), (1.0, 2.0, 0.3), (1.0, 3.0, 0.3),
            (2.0, 2.0, 0.3),
            (3.0, 2.0, 0.3), (3.0, 3.0, 0.3)
        ],
        'ceiling_edge': [
            (1.0, 1.0, 0.3), (2.0, 1.0, 0.3), (3.0, 1.0, 0.3)
        ],
        'trimSheet_LP': [
            (3.0, 3.0, 0.0)
        ],
    }


KITS = {
    'STANDARD': {
        'label': "Standard",
        'description': "Modular Set with full height wall segments",
        'meshlist': lambda H, segments: {
            'wall':
                [(w, 0.5, H) for w in wall_widths(H)],
            'corner':
                [(1.0, 1.0, H), (2.0, 2.0, H)],
            'column':
                [(1.0, 1.0, H)],
        },
    },
    'VERTICAL': {
        'label': "Vertical",
        'description': "Modular Set with segmented walls in (top, middle, bottom) segments",
        'meshlist': lambda H, segments: {
            'wall_top':
                [(w, 0.5, 1.0) for w in wall_widths(H)],
            'wall_middle':
                [(w, 0.5, H - 2.0) for w in wall_widths(H)],
            'wall_bottom':
                [(w, 0.5, 1.0) for w in wall_widths(H)],
            'column':
                [(1.0, 1.0, H)],
        },
    },
    'UNIVERSAL': {
        'label': "Universal",
        'description': "Modular Set with segmented walls of equal interchangable height",
        'meshlist': lambda H, segments: {
            'wall_segment':
                [(w, 0.5, 1.0) for w in wall_widths(H)] * segments,
            'column':
                [(1.0, 1.0, H)],
        },
    },
}


MODKIT_ITEMS = [(key, kit['label'], kit['description']) for key, kit in KITS.items()]


def wall_widths(H):
    return [1.0, 2.0, 3.0] + ([4.0] if H == 4 else [])


def build_meshlist(kit_key, height, segments):
    return {
        **common_parts(),
        **KITS[kit_key]['meshlist'](height, segments),
    }
