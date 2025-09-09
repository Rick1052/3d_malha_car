import numpy as np
import open3d as o3d


def generate_test_points(mesh: o3d.geometry.TriangleMesh, num_points=200):
    pcd = mesh.sample_points_uniformly(number_of_points=num_points)
    points = np.asarray(pcd.points)
    colors = np.asarray(pcd.colors)

    if colors.size == 0:
        colors = np.tile([[0.8, 0.1, 0.1]], (points.shape[0], 1))  # vermelho padrão

    print(f"Pontos gerados: {points.shape}")
    return points, colors
