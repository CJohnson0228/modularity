# SPDX-License-Identifier: [GPL-3.0-or-later]
# Modularity
# Copyright (C) 2026 C.M. "Pappy" Johnson

import bpy
from . import engine
from . import midpoly
from . import modkit
from . import properties
from . import i18n

def register():
    modkit.register()
    midpoly.register()
    engine.register()
    properties.register()
    i18n.register()


def unregister():
    i18n.unregister()
    properties.unregister()
    engine.unregister()
    midpoly.unregister()
    modkit.unregister()

if __name__ == "__main__":
    register()
