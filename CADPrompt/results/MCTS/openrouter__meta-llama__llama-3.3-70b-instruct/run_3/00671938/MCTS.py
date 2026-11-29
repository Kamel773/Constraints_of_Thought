from cadquery import cq

diameter = 0.419231
height = 0.75
radius = diameter /2

# Create a sketch of two overlapping circles
sketch = cq.Sketch()
sketch.circle((0, 0), radius)
sketch.circle((0.175, 0), radius)

# Extrude the sketch to the specified height to form the cylindrical object
result = sketch.extrude(height)

# Position the cylindrical object at the specified coordinates
first_cylinder = result.translate((-0.09259, -0.022198, height/2))
second_cylinder = result.translate((0.082574, 0.01872, height/2))

# Combine the two cylinders into a single object
combined = first_cylinder.union(second_cylinder)

# Save the output as an STL file
combined.val().exportStl("MCTS.stl")