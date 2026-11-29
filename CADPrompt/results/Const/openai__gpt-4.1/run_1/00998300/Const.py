import cadquery as cq

# Parameters (all in meters)
vertical_length = 0.036        # X length (thickness)
vertical_width = 0.0135        # Y width
vertical_height = 0.9          # Z height

horizontal_length = 0.24       # Y length (bar extends left/right)
horizontal_width = 0.0135      # Z thickness (same as vertical width)
horizontal_extrude = 0.036     # X thickness (same as vertical length)
h_bar_offset_from_top = 0.15   # Distance from top face to bar's bottom

# Step 1 & 2: Vertical stem (long cuboid)
vertical_body = (
    cq.Workplane("XY")
    .rect(vertical_length, vertical_width)
    .extrude(vertical_height)
)

# Step 3: Horizontal bar sketch on YZ plane
# We'll place the center of the bar in Y to match the stem's center,
# and its bottom face at Z = vertical_height - h_bar_offset_from_top - horizontal_width/2,
# since the rectangle is centered on its sketch plane.
bar_center_z = vertical_height - h_bar_offset_from_top - horizontal_width/2

# The bar must be extruded along X, so we sketch it on the YZ plane,
# at the appropriate position in Z and Y, and extrude symmetrically in X.
horizontal_bar = (
    cq.Workplane("YZ")
    .center(0, bar_center_z)              # center in Y (vertical), Z (height)
    .rect(horizontal_length, horizontal_width)
    .extrude(horizontal_extrude, both=True)
)

# Step 4: Position the bar so its X center aligns with the vertical body's front face
# The vertical body extends from X = -vertical_length/2 to +vertical_length/2.
# The bar should stick out from the front face (say, positive X), so we'll shift it in X by:
# (vertical_length/2) + (horizontal_extrude/2)
horizontal_bar = horizontal_bar.translate((vertical_length/2 + horizontal_extrude/2, 0, 0))

# Step 5: Fuse (union) the bar and stem
result = vertical_body.union(horizontal_bar)

# Export
result.val().exportStl("Const.stl")