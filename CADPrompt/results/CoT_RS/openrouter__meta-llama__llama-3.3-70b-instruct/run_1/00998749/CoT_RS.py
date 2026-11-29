import open3d as o3d
import numpy as np

# Create a 3D point cloud
pcd = o3d.geometry.PointCloud()
pcd.points = o3d.utility.Vector3dVector(np.random.rand(100, 3))

# Estimate the normals of the point cloud
pcd.estimate_normals(search_param=o3d.geometry.KDTreeSearchParamHybrid(radius=0.1, max_nn=30))

# Create a mesh from the point cloud
poisson_mesh = o3d.geometry.TriangleMesh.create_from_point_cloud_poisson(pcd, depth=8, width=0, scale=1.1, linear_fit=False)

# Export the mesh as an STL file
o3d.io.write_triangle_mesh("CoT_RS.stl", poisson_mesh)