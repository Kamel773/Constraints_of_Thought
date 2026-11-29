import cadquery as cq

# Step 1: Create the main base rectangle
base_length = 0.75
base_width = 0.75
base_height = 0.00195

base = (
    cq.Workplane("XY")
    .box(base_length, base_width, base_height, centered=(True, True, False))
)

# Step 2: Create the smaller rectangle
small_length = 0.281257
small_width = 0.0625
small_height = base_height  # Must match height for coplanarity

# Step 3 & 4: Positioning the small rectangle
# The base rectangle is centered at (0, 0) on the XY plane, bottom at Z=0
# Right edge of base is at x = base_length / 2
# Bottom edge of small rectangle should be at y = 0 (center_y of base) - small_width/2
small_x = (base_length / 2) + (small_length / 2)  # Center x of small rectangle
small_y = 0  # Center y is at base center
small_y_shift = 0  # But need to offset vertically so that the bottom is at center_y - (small_width/2)
# So, the center_y of the small rectangle should be:
small_center_y = 0 + (small_width/2)

small = (
    cq.Workplane("XY")
    .box(small_length, small_width, small_height, centered=(True, True, False))
    .translate((small_x, small_center_y, 0))
)

# Step 6: Fuse the two solids
result = base.union(small)

# Export STL
result.val().exportStl("Const.stl")