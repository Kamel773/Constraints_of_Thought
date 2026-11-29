import cadquery as cq

# Dimensions for the base
base_length = 0.00875   # X direction
base_width = 0.74801    # Y direction
base_height = 0.03125   # Z direction

# Dimensions for the cutout
cutout_width = 0.1625   # X direction
cutout_height = 0.0125  # Y direction
cutout_offset_x = 0.01875 # X offset from left edge
cutout_offset_y = 0.0     # Y offset from bottom edge

# 1. Create the base
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# 2. Create the cutout as a box and position it appropriately
# The base is centered at (0,0), so compute the coordinates for the cutout center
base_min_x = -base_length / 2
base_min_y = -base_width / 2

cutout_center_x = base_min_x + cutout_offset_x + cutout_width / 2
cutout_center_y = base_min_y + cutout_offset_y + cutout_height / 2

cutout = (
    cq.Workplane("XY")
    .workplane(offset=0)  # At base
    .center(cutout_center_x, cutout_center_y)
    .rect(cutout_width, cutout_height)
    .extrude(base_height)
)

# 3. Subtract the cutout from the base
result = base.cut(cutout)

# Export the result as STL
result.val().exportStl("MCTS.stl")