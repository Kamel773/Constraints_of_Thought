from cadquery import cq

# Create a sketch of a square with a length and width of 0.86802 units.
result = cq.Workplane("XY").rect(0.86802, 0.86802)

# Extrude the square to a height of 0.152284 units to form a 3D object.
result = result.extrude(0.152284)

# Attach a fillet with a radius of 0.01 units to all edges of the 3D object.
result = result.edges(">Z").fillet(0.01)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")