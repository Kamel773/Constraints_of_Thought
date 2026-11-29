from cadquery import cq

# Create a sketch of a circle with a radius of 0.27226 units
result = cq.Workplane("XY").circle(0.27226).extrude(1.23718)

# Position the cylinder to be centered at the origin
result = result.translate((0, 0, 0))

# Save the output as an STL file
result.val().exportStl("MCTS.stl")