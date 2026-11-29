from cadquery import cq

# Create a square sketch
square = cq.Workplane('XY').rect(0.32592,0.32592).extrude(0.023387)

# Create a right-angle triangle sketch
triangle = (cq.Workplane('XY')
                 .moveTo(0, 0.32592)
                 .lineTo(0.32592, 0.32592)
                 .lineTo(0.32592, 0)
                 .close())

# Extrude the triangle sketch
triangle = triangle.extrude(0.023387)

# Combine the square and triangle sketches
combined = square.union(triangle)

# Save the result as an STL file
combined.val().exportStl("CoT.stl")