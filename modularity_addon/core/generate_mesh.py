import bmesh
import bpy


def generate_box(name, x_dim, y_dim, z_dim, collection):
    # Build mesh vertices & faces
    mesh = bpy.data.meshes.new(name=f"{name}_Data")
    obj = bpy.data.objects.new(name=name, object_data=mesh)
    collection.objects.link(obj)
    obj.location = (0.0, 0.0, 0.0)

    bm = bmesh.new()
    v0 = bm.verts.new((0.0, 0.0, 0.0))
    v1 = bm.verts.new((x_dim, 0.0, 0.0))
    v2 = bm.verts.new((x_dim, y_dim, 0.0))
    v3 = bm.verts.new((0.0, y_dim, 0.0))
    v4 = bm.verts.new((0.0, 0.0, z_dim))
    v5 = bm.verts.new((x_dim, 0.0, z_dim))
    v6 = bm.verts.new((x_dim, y_dim, z_dim))
    v7 = bm.verts.new((0.0, y_dim, z_dim))

    bm.faces.new((v3, v2, v1, v0))
    bm.faces.new((v4, v5, v6, v7))
    bm.faces.new((v0, v1, v5, v4))
    bm.faces.new((v2, v3, v7, v6))
    bm.faces.new((v3, v0, v4, v7))
    bm.faces.new((v1, v2, v6, v5))

    bm.normal_update()
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()

    return obj


def generate_plane(name, x_dim, y_dim, collection):
    # generate vertices and face
    mesh = bpy.data.meshes.new(name=f"{name}_Data")
    obj = bpy.data.objects.new(name=name, object_data=mesh)
    collection.objects.link(obj)
    obj.location = (0.0, 0.0, 0.0)

    bm = bmesh.new()
    v0 = bm.verts.new((0.0, 0.0, 0.0))
    v1 = bm.verts.new((x_dim, 0.0, 0.0))
    v2 = bm.verts.new((x_dim, y_dim, 0.0))
    v3 = bm.verts.new((0.0, y_dim, 0.0))

    bm.faces.new((v0, v1, v2, v3))
    bm.to_mesh(mesh)
    bm.free()
    return obj
