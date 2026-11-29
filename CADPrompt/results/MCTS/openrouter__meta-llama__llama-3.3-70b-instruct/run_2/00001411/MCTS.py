from cadquery import cq

# Create a sketch of a circle with a radius of 0.014425 units to serve as the base of the cylinder.
result = cq.Workplane("XY").circle(0.014425).extrude(1.5)

# Position the cylinder at the desired coordinates in the 3D space to complete the model.
# For this example, we'll place it at the origin (0, 0, 0)
result = result.translate((0, 0, 0))

# Save the output as an STL file
result.val().exportStl("MCTS.stl")