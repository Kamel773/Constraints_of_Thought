import cadquery as cq

# Parameters (in meters)
stem_length = 0.036  # depth (extrusion direction)
stem_width = 0.0135  # width (X direction)
stem_height = 0.9    # height (Z direction)

bar_length = 0.24    # length of T-bar (X direction)
bar_width = 0.0135   # thickness (Y direction), same as stem
bar_thickness = 0.036  # extrusion depth for bar, same as stem_length

bar_offset_from_top = 0.15  # vertical offset from top (Z direction)

# STEP 1 & 2: Create the T stem (vertical part)
stem = (
    cq.Workplane("XY")
    .rect(stem_width, stem_length)
    .extrude(stem_height)
)

# STEP 3: Create the T bar (horizontal part)
# The bar should be centered horizontally on the stem's X axis
# and its bottom face 0.15m below the top of the stem.
# Calculate the Z position of the bar's bottom:
bar_bottom_z = stem_height - bar_offset_from_top - bar_width  # bottom face Z

# The bar is wider than the stem (bar_length > stem_width)
# The bar is extruded in Y (use .rect in XY, extrude in Y)
# We'll sketch the bar in the XZ plane, then extrude along Y.
# Since stem is extruded in Z, and its profile is in XY, we need to match bar orientation.
# Instead, for consistency, we'll use the same XY plane, extrude in Z as the stem, then rotate if needed.

# We'll make the bar as a box and position it accordingly:
# Center the bar horizontally with the stem (X axis)
bar_center_x = 0  # both stem and bar are centered on X
bar_center_y = 0  # both at Y=0
# The bar's bottom face is bar_bottom_z, so its center is:
bar_center_z = bar_bottom_z + bar_width / 2

bar = (
    cq.Workplane("XY")
    .center(bar_center_x, bar_center_y)
    .box(bar_length, bar_thickness, bar_width, centered=[True, True, False])
    .translate((0, 0, bar_bottom_z))
)

# STEP 6: Union the bar and the stem
result = stem.union(bar)

# Export to STL
result.val().exportStl("Const.stl")