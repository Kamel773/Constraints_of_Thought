from cadquery import cq

# Define the parameters
extrude_length = 0.75
mid_length = 0.234841
bottom_length = 0.11742
mid_height = 0.280088
bottom_height = 0.279461
top_height = 0.204477
mid_shift = 0.004644
bottom_shift = 0.002349

# Create a new CadQuery assembly
pentagonal_prism = (cq.Workplane("XY")
                       .moveTo(-mid_length/2 + mid_shift, 0)
                       .lineTo(-bottom_length/2 + bottom_shift, -bottom_height)
                       .lineTo(bottom_length/2 + bottom_shift, -bottom_height)
                       .lineTo(mid_length/2 + mid_shift, 0)
                       .lineTo(0, top_height)
                       .close()
                       .extrude(extrude_length))

# Save the output as an STL file
pentagonal_prism.val().exportStl("CoT.stl")