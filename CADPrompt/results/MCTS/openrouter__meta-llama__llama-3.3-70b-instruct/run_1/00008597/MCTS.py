from cadquery import cq

# Create a square base sketch with a length of 1.5 units and a width of 1.5 units.
result = cq.Workplane("XY").rect(1.5, 1.5)

# Extrude the square base sketch to a height of 0.75 units to create the 3D object.
result = result.extrude(0.75)

# Position the resulting 3D object at the desired coordinates in the CAD workspace.
# For this example, we'll place it at the origin (0, 0, 0)
result = result.translate((0, 0, 0))

# Save the output as an STL file
result.val().exportStl("MCTS.stl")