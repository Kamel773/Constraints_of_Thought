import cadquery as cq

# Parameters
top_height = 0.204477
mid_length = 0.234841
mid_shift = 0.004644
bottom_length = 0.11742
bottom_shift = 0.002349
bottom_height = 0.279461
extrude_length = 0.75

# Define pentagon vertices (in XY plane)
p1 = (0, top_height)  # Top vertex
p2 = (-mid_length/2 + mid_shift, 0)  # Middle left vertex
p3 = (-bottom_length/2 + bottom_shift, -bottom_height)  # Bottom left vertex
p4 = (bottom_length/2 + bottom_shift, -bottom_height)   # Bottom right vertex
p5 = (mid_length/2 + mid_shift, 0)   # Middle right vertex

# Create the pentagonal face by connecting the points in order
pentagon = cq.Workplane("XY").polyline([p1, p2, p3, p4, p5, p1]).close().extrude(extrude_length)

# Export to STL
pentagon.val().exportStl("CoT.stl")