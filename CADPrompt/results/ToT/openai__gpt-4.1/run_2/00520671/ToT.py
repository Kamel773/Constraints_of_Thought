import cadquery as cq

# Main cylinder parameters
d1 = 1.5  # diameter of main cylinder
h1 = 0.06  # height of main cylinder

# Inner cylinder parameters
d2 = 0.75  # diameter of inner cylinder
h2 = 0.375  # height of inner cylinder

# Rectangle cut parameters
rect_len = 0.21  # along X (length)
rect_wid = 0.45  # along Y (width)
rect_pad = 0.12  # padding from outer edge (along +X)

# Create main cylinder
result = cq.Workplane("XY").circle(d1/2).extrude(h1)

# Create second (inner) cylinder on center of main cylinder, extruded up
result = result.union(
    cq.Workplane("XY").circle(d2/2).extrude(h2)
)

# Calculate rectangle center X position
# The right edge of the rectangle should be (d1/2 - rect_pad) from the center.
# So center_x = (d1/2 - rect_pad) - (rect_len/2)
rect_center_x = (d1/2 - rect_pad) - (rect_len/2)
rect_center_y = 0
rect_center_z = h1/2  # Place in middle of first cylinder's height

# Cut rectangle (extrude through all)
result = result.cut(
    cq.Workplane("XY")
      .center(rect_center_x, rect_center_y)
      .rect(rect_len, rect_wid)
      .extrude(h1*2, both=True)
)

# Export to STL
result.val().exportStl("ToT.stl")