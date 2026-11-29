import cadquery as cq

# Base dimensions
base_length = 0.9375
base_width = 1.5
base_height = 0.375

# L-shape arm dimensions
l_arm1_length = 0.234375  # short arm along X
l_arm1_height = 0.328125  # short arm along Y
l_arm2_length = base_length  # long arm along X
l_thickness = 0.234375  # thickness of both arms (same as arm1_length)

# Extrude height for L-shape (let's assume same as l_arm1_height)
l_extrude_height = 0.328125

# Start with the base block centered at origin (0,0,0) in Z
result = cq.Workplane("XY").box(base_length, base_width, base_height)

# Coordinates for the L-shape sketch placement:
# Place L-shape at the top face, aligned with (-base_length/2, -base_width/2)
# We will sketch the L such that its inner corner is at (0,0)
l_origin_x = -base_length/2
l_origin_y = -base_width/2
l_origin_z = base_height/2  # top face of the base

# Create the L-shape 2D profile in the XY plane, then extrude
l_shape = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(l_arm2_length, 0)
    .lineTo(l_arm2_length, l_thickness)
    .lineTo(l_thickness, l_thickness)
    .lineTo(l_thickness, l_arm1_height)
    .lineTo(0, l_arm1_height)
    .close()
)

# Position the L-shape sketch at the correct corner and on top of the base
l_feature = (
    l_shape
    .translate((l_origin_x, l_origin_y, l_origin_z))
    .extrude(l_extrude_height)
)

# Combine base and L-feature
result = result.union(l_feature)

# Shift the whole structure up by half the base height to center it vertically
result = result.translate((0, 0, base_height/2))

result.val().exportStl("MCTS_with_Const.stl")