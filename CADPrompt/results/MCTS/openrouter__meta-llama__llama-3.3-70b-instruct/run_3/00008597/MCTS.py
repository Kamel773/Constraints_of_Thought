from cadquery import cq

# Create a square base sketch with a length of 1.5 units and a width of 1.5 units.
result = cq.Workplane("XY").rect(1.5, 1.5)

# Extrude the square base sketch to a height of 0.75 units.
result = result.extrude(0.75)

# Position the extruded square at the desired coordinates in the 3D space.
# For this example, we will position it at the origin (0, 0, 0)
result = result.translate((0, 0, 0))

# Export the result to an STL file
result.val().exportStl("MCTS.stl")