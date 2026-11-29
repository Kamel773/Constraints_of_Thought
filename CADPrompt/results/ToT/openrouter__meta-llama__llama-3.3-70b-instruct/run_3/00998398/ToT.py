from cadquery import cq

top_height = 0.204477
mid_length = 0.234841
bottom_length = 0.11742
mid_height = 0.280088
bottom_height = 0.279461
mid_shift = 0.004644
bottom_shift = 0.002349
extrude_length = 0.75

# Create a new CADQuery script
result = cq.Workplane("XY").moveTo(-mid_length/2 + mid_shift, 0).lineTo(-bottom_length/2 + bottom_shift, -bottom_height).lineTo(bottom_length/2 + bottom_shift, -bottom_height).lineTo(mid_length/2 + mid_shift, 0).lineTo(0, top_height).close()

# Extrude the sketch to form a 3D prism
result = result.extrude(extrude_length)

# Save the result as an STL file
result.val().exportStl("ToT.stl")