from cadquery import cq

# Create a square sketch with each side measuring 0.32592 units as the base of the irregular rhombus object.
result = cq.Workplane("XY").rect(0.32592, 0.32592).extrude(0.023387)

# Sketch a right-angle triangle with two edges matching the length of the square's sides and attach it to the top of the square,
# ensuring one of the shorter right-angle edges aligns with the square.
triangle = cq.Workplane("XY").moveTo(0, 0.32592).lineTo(0.32592, 0.32592).lineTo(0.32592, 0).close().extrude(0.023387)

# Union the square and triangle to create the irregular rhombus object.
result = result.union(triangle)

# Fillet the edges of the combined shape
result = result.edges("<Z").fillet(0.0001)

# Save the output with.val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")