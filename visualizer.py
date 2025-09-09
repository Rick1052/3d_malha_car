import open3d as o3d


def visualize(mesh, pcd):
    o3d.visualization.draw_geometries(
        [mesh, pcd],
        window_name="3D Viewer",
        width=1024,
        height=768,
        mesh_show_back_face=True
    )
