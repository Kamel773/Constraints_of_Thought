import open3d as o3d
import numpy as np

# Create a simple 3D mesh
vertices = np.array([[0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0]])
triangles = np.array([[0, 1, 2], [2, 3, 0]])

mesh = o3d.geometry.TriangleMesh()
mesh.vertices = o3d.utility.Vector3dVector(vertices)
mesh.triangles = o3d.utility.Vector3iVector(triangles)

# Compute triangle normals and export the mesh to an STL file
mesh.compute_triangle_normals()
o3d.io.write_triangle_mesh('CoT_RS.stl', mesh)