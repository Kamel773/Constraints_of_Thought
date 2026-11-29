from cadquery import cq

# Define the points for the star shape
points = [(0, 0.07722659), (1489577, 0.03904715), (7129721, 0.03904715), (1778815, 0.01070181), (0.05105054, -0.0378901), (0, -0.0083879), (-539429, 0.03470857), (-2183747, 0.006074), (-7071871, 0.02429601), (-1865585, 0.036444), (0.0, 0.0772265)]

# Create a sketch of the star shape
star_sketch = cq.Sketch()
for i, point in enumerate(points):
    if i == 0:
        star_sketch = star_sketch.vertex(*point)
    if i < len(points) - 1:
        star_sketch = star_sketch.line(to=points[i+1])
    elif i == len(points) - 1:
        star_sketch = star_sketch.line(to=points[0])  # Close the polyline

# Extrude the star shape sketch
star_shape = star_sketch.extrude(634998086654784)

# Scale the entire 3D star-shaped object
scaled_star = star_shape.scale(9.711714302145034)

# Export the scaled star-shaped object as an STL file
scaled_star.val().exportStl("MCTS.stl")