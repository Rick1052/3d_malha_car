import open3d as o3d


def load_mesh(path: str):
    mesh = o3d.io.read_triangle_mesh(path)
    mesh.compute_vertex_normals()

    if not mesh.has_triangles():
        raise RuntimeError("❌ A malha não contém faces triangulares válidas.")

    print(f"Malha carregada: {len(mesh.vertices)} vértices, {len(mesh.triangles)} faces")
    return mesh
