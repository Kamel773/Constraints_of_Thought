from cadquery import cq

# Create a base sketch of a rectangle with a length of 0.66788 units and a width of 0.75 units centered at the origin in the XY plane.
result = cq.Workplane("XY").rect(0.66788, 0.75, centered=True)

# Extrude the sketch to a height of 0.32847 units to create the three-dimensional rectangular solid.
result = result.extrude(0.32847)

# The positioning is implicitly handled by the centered=True argument in the rect method

# Export the result as an STL file
result.val().exportStl("MCTS.stl")