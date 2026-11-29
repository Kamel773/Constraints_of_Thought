import cadquery as cq

# Parameters
top_height = 0.204477
mid_length = 0.234841
bottom_length = 0.11742
mid_height = 0.280088  # Not directly used, provided for reference
bottom_height = 0.279461
mid_shift = 0.004644
bottom_shift = 0.002349
extrude_length = 0.75

# Define pentagon points (in XY plane)
p0 = (0, top_height)  # top vertex
p1 = (-mid_length/2 + mid_shift, 0)  # middle left
p2 = (-bottom_length/2 + bottom_shift, -bottom_height)  # bottom left
p3 = (bottom_length/2 + bottom_shift, -bottom_height)  # bottom right
p4 = (mid_length/2 + mid_shift, 0)  # middle right

points = [p0, p1, p2, p3, p4]

# Create the pentagonal prism
result = (
    cq.Workplane("XY")
      .polyline(points)
      .close()
      .extrude(extrude_length)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")