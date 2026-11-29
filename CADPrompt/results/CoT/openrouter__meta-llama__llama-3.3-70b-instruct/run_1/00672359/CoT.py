from cadquery import cq

# Create a sketch of a square with each side measuring 0.32592 units
square = cq.Workplane('XY').rect(0.32592, 0.32592).extrude(0.023387)

# Create a sketch of a right-angle triangle
triangle = cq.Workplane('XY').moveTo(0, 0.32592).lineTo(0.32592, 0.32592).lineTo(0.32592, 0).close().extrude(0.023387)

# Combine the square and triangle sketches
combined = square.union(triangle)

# Save the output as an STL file
combined.val().exportStl("CoT.stl")