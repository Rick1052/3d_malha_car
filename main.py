import open3d as o3d
from mesh_loader import load_mesh
from point_generator import generate_test_points
from visualizer import visualize


def main():
    # Carrega a malha
    mesh = load_mesh("models/car.obj")

    # Gera pontos de teste
    points, colors = generate_test_points(mesh, num_points=500)

    # Cria nuvem de pontos do Open3D
    pcd = o3d.geometry.PointCloud()
    pcd.points = o3d.utility.Vector3dVector(points)
    pcd.colors = o3d.utility.Vector3dVector(colors)

    # Visualiza
    visualize(mesh, pcd)


if __name__ == "__main__":
    main()
