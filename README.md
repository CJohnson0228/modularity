# Modularity

A Blender extension for building modular environment kits for game engines.
It sets up the kit pieces, prepares them for a mid-poly/mesh-decal workflow and sets the scene up for the target engine,
so an artist can start modelling instead of making boxes and fixing names and origins by hand.

> **Status: in active development.** This is a project that I'm building and learning from as I go.
> The parts marked *working* are usable now; the others are planned or partly built.

## Features

All tools are in the 3D Viewport sidebar (press **N**) under the **Modularity** tab.

### Modular Kit Generator: *working*

Builds one of each kit piece in the current scene, correctly sized, with its origin at the world origin
and no transforms to apply, so every piece is ready to export.

- **Kit types**
  - **Standard**: walls, corners and columns run full height, from floor to ceiling.
  - **Vertical**: walls split into bottom, middle and top pieces, each with a fixed position.
    The middle piece gets taller as the wall height goes up.
  - **Universal**: walls built from interchangeable 1 m segments that fit at any level.
    With 8 segment variations, a 4 m wall has 8⁴ = 4,096 possible combinations (1,680 with no repeats).
- **Wall height**: 3 m or 4 m.
- **Shared parts** for every kit: floors, floor edges, ceilings, ceiling edges and a trim sheet plane.
- **Engine-ready names** in centimetres, e.g. `SM_wall_100_50_300` or `SM_wall_segment_B_200_50_100`.
- **Safe to run again**: existing pieces are never overwritten. Click again to restore a deleted piece,
  or raise the segment count to add new variations.

### Mid-Poly Setup: *working*

Prepares the selected meshes for a mid-poly workflow (bevelled edges with weighted normals):
smooth shading, a Bevel modifier (width and segments) and a Weighted Normal modifier
(Keep Sharp, Face Influence). Running it again updates the settings instead of stacking duplicate modifiers.

### Engine Setup: *in progress*

Choose **UE5** or **Unity** and an export folder. Presets cover units and scale, normal map format
(DirectX / OpenGL) and FBX export settings. The settings and presets are in place; the Apply button is being built.

## Roadmap

- [ ] Generator calls the mid-poly setup on new pieces automatically
- [ ] Layout button: spread the pieces out for presentation screenshots and modelling
- [ ] Kit materials (`M_mat_a`, `M_mat_b`, `M_mat_c`, `M_trimsheet`), assigned when the kit is generated
- [ ] Sort the pieces into collections by part
- [ ] Export prep: apply modifiers and transforms, return pieces to the origin, check names, remove unused material slots
- [ ] Engine Setup: apply scene units and scale, batch FBX export
- [ ] Corner pieces for the Vertical and Universal kits

## Installation

Requires Blender 4.2 or newer. Developed and tested on Blender 5.3.

1. Download this repository as a .zip, or zip the `modularity_addon` folder.
2. In Blender: **Edit → Preferences → Get Extensions**, open the **⌄** menu at the top right, then **Install from Disk…**
3. Select the .zip. The **Modularity** tab appears in the 3D Viewport sidebar.

## Project structure

Each tool is its own folder with the same four files, so every new tool follows the same pattern.
Code that several tools need lives in `core/`.

```
modularity_addon/
├── blender_manifest.toml   extension metadata
├── __init__.py             registers every tool
├── properties.py           Scene.modularity: one settings group per tool
├── core/                   shared code, called by the tools (nothing registered here)
│   ├── generate_mesh.py    box and plane builders with the origin at the corner
│   ├── mesh_setup.py       mid-poly modifiers
│   └── naming.py           engine naming (SM_<part>_<x>_<y>_<z> in cm)
├── modkit/                 Modular Kit Generator
├── midpoly/                Mid-Poly Setup
└── engine/                 Engine Setup
    ├── operators.py        what the buttons do
    ├── panels.py           the sidebar UI
    ├── presets.py          data tables (plain Python, no bpy)
    └── properties.py       the user's settings, saved in the .blend
```

## License

GPL-3.0-or-later. See `LICENSE`.
