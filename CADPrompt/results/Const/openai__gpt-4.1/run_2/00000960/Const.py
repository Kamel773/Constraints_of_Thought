import cadquery as cq

# Step 1: Create the first rectangle as a thin base plate
base_length = 0.75
base_width = 0.75
base_height = 0.00195
base_plate = (
    cq.Workplane("XY")
    .box(base_length, base_width, base_height, centered=(True, True, False))
)

# Step 2: Create the second smaller rectangle
small_length = 0.281257
small_width = 0.0625
small_height = 0.00195
small_rect = (
    cq.Workplane("XY")
    .box(small_length, small_width, small_height, centered=(True, True, False))
)

# Step 3 & 4: Position the second rectangle
# Calculate translation needed
# Base plate is centered at (0,0), bottom at Z=0
# Its right edge X position: +base_length/2
# Small rectangle's left edge should be at this X; its center should be right edge + small_length/2
small_rect_x = (base_length / 2) + (small_length / 2)
# For Y: base minY is -base_width/2; bottom edge should be at minY + base_width/2, so:
small_rect_y = (-base_width / 2) + (base_width / 2) + (small_width / 2)  # center at (0, small_width/2)
# Y center = minY (of base) + base_width/2 + small_width/2
small_rect_y = (0) + (small_width / 2)
# Z: coplanar at Z=0
small_rect = small_rect.translate((small_rect_x, small_rect_y, 0))

# Step 6: Fuse the two rectangles
result = base_plate.union(small_rect)

# Export
result.val().exportStl("Const.stl")