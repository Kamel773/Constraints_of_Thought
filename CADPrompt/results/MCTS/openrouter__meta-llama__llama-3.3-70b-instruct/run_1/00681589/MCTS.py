# Import the necessary CadQuery library
from cadquery import cq

# Define the points for the star shape
points = [(0, 0.07722659), (0.01489577, 0.03904715), (0.07129721, 0.03904715), (0.01778815, 0.01070181), (0.05105054, -0.0378901), (0, -0.0083879), (-0.0539429, -0.03470857), (-0.02183747, 0.006074), (-0.07071871, 0.02429601), (-0.01865585, 0.036444), (0.0, 0.0772265)]

# Create a new CadQuery object
obj = cq

# Create a sketch of the star shape
star_sketch = obj.Sketch()
for i, point in enumerate(points):
    if i == 0:
        star_sketch = star_sketch.vertex(*point)
    else:
        star_sketch = star_sketch.lineTo(*point)
star_sketch = star_sketch.close()

# Extrude the star shape sketch by a height of 0.0634998086654784 units
star_obj = star_sketch.extrude(0.0634998086654784)

# Scale the entire 3D star-shaped object by a factor of 9.711714302145034
scaled_star_obj = star_obj.scale((9.711714302145034, 9.711714302145034, 9.711714302145034))

# Output the final star-shaped 3D object as a CAD model
result = scaled_star_obj.val().exportStl("MCTS.stl")