import cadquery as cq

# Parameters
top_height = 0.204477
mid_length = 0.234841
bottom_length = 0.11742
mid_height = 0.280088  # Not used in the points, but listed
bottom_height = 0.279461
extrude_length = 0.75
mid_shift = 0.004644
bottom_shift = 0.002349

# Define the pentagon points in XY plane (CCW order)
p1 = (0, top_height)  # Top vertex
p2 = (-mid_length/2 + mid_shift, 0)  # Middle left
p3 = (-bottom_length/2 + bottom_shift, -bottom_height)  # Bottom left
p4 = (bottom_length/2 + bottom_shift, -bottom_height)  # Bottom right
p5 = (mid_length/2 + mid_shift, 0)  # Middle right

pentagon_pts = [p1, p2, p3, p4, p5]

# Create the 3D prism
result = (
    cq.Workplane("XY")
      .polyline(pentagon_pts)
      .close()
      .extrude(extrude_length)
)

# Export to STL
result.val().exportStl("ToT.stl")