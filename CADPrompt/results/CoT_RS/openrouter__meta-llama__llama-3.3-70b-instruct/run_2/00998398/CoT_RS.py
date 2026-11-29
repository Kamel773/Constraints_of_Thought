from cadquery import cq

# Define the parameters
extrude_length = 0.75
mid_length = 0.234841
bottom_length = 0.11742
mid_height = 0.280088
top_height = 0.204477
bottom_height = 0.279461
mid_shift = 0.004644
bottom_shift = 0.002349

# Create a new CadQuery object
result = cq.Workplane("XY").moveTo(0, top_height).lineTo(-mid_length/2 + mid_shift, 0).lineTo(-bottom_length/2 + bottom_shift, -bottom_height).lineTo(bottom_length/2 + bottom_shift, -bottom_height).lineTo(mid_length/2 + mid_shift, 0).close().extrude(extrude_length)

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")