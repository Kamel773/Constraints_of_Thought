import numpy as np
from stl import mesh

# Define the 8 vertices of the cube
vertices = np.array([[0, 0, 0],
                     [1, 0, 0],
                     [1, 1, 0],
                     [0, 1, 0],
                     [0, 0, 1],
                     [1, 0, 1],
                     [1, 1, 1],
                     [0, 1, 1]])

# Define the 12 triangles of the cube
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
cube = mesh.Mesh(np.zeros(len(faces), dtype=mesh.Mesh.dtype))
for i, f in enumerate(faces):
    for j in range(3):
        cube.vectors[i][j] = vertices[f[j]]

cube.save('CoT_RS.stl')