# Import the CadQuery library
from cadquery import cq

# Define the parameters
extrude_length = 0.75
mid_length = 0.234841
bottom_length = 0.11742
mid_height =0.2888
top_height = 0.204477
bottom_height =0.279461
mid_shift = 0.004644
bottom_shift =0.002349

# Create a new CadQuery object
result = cq.Workplane("XY").moveTo(-mid_length/2 + mid_shift, 0).lineTo(-bottom_length/2 + bottom_shift, -bottom_height).lineTo(bottom_length/2 + bottom_shift, -bottom_height).lineTo(mid_length/2 + mid_shift, 0).lineTo(0, top_height).close()

# Extrude the sketch to form the 3D pentagonal prism
result = result.extrude(extrude_length * (top_height + bottom_height) * 1.9)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")