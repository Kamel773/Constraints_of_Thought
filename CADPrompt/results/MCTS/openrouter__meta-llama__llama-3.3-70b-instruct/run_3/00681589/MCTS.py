from cadquery import Assembly, Color, cq

# Define the points for the star shape
points = [(0, 0.07722659), (0.01489577, 0.03904715), (0.07129721, 0.03904715), (0.01778815, 0.01070181), (0.05105054, -0.0378901), (0, -0.0083879), (-0.0539429, -0.03470857), (-0.02183747, 0.006074), (-0.07071871, 0.02429601), (-0.01865585, 0.036444), (0.0, 0.0772265)]

# Create a sketch of the star shape
star_sketch = cq.Sketch()
for i, point in enumerate(points):
    if i == 0:
        star_sketch = star_sketch.move(*point)
    else:
        star_sketch = star_sketch.line(*point)
star_sketch = star_sketch.close()

# Extrude the star-shaped sketch by a height of 0.0634998086654784 units
star_shape = star_sketch.extrude(0.0634998086654784)

# Scale the entire 3D star-shaped object by a factor of 9.711714302145034
scaled_star = star_shape.scale(9.711714302145034)

# Position the scaled 3D star-shaped object at the desired coordinates and orientation in the CAD environment
final_star = scaled_star

# Save the output as an STL file
final_star.val().exportStl("MCTS.stl")