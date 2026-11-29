# Import necessary libraries
from stl import mesh
import numpy as np

# Define the vertices and faces of the mesh
vertices = np.array([[0, 0, 0],
                     [1, 0, 0],
                     [1, 1, 0],
                     [0, 1, 0],
                     [0, 0, 1],
                     [1, 0, 1],
                     [1, 1, 1],
                     [0, 1, 1]])

faces = np.array([[0, 1, 2],
                   [0, 2, 3],
                   [4, 5, 6],
                   [4, 6, 7],
                   [0, 1, 5],
                   [0, 5, 4],
                   [1, 2, 6],
                   [1, 6, 5],
                   [2, 3, 7],
                   [2, 7, 6],
                   [0, 3, 7],
                   [0, 7, 4]])

# Create the mesh
mesh_data = mesh.Mesh(np.zeros(len(faces), dtype=mesh.Mesh.dtype))
for i, f in enumerate(faces):
    for j in range(3):
        mesh_data.vectors[i][j] = vertices[f[j]]

# Save the mesh to an STL file
mesh_data.save('CoT_RS.stl')