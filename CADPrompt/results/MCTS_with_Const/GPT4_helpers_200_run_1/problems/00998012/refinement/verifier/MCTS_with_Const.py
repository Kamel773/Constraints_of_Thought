import cadquery as cq

# Base rectangle dimensions
base_length = 0.9375
base_width = 1.5
base_height = 0.375

# L-shape arm dimensions
l_arm1_length = 0.234375  # short arm (along X)
l_arm1_height = 0.328125  # height of short arm (along Y)
l_arm2_length = base_length  # long arm uses base length
l_thickness = 0.234375      # arm thickness (along Y)
l_extrude = 0.234375        # L block thickness (extruded vertically, along Z)

# Create the base block, centered at the origin
base = cq.Workplane("XY").box(base_length, base_width, base_height)

# Create 2D L-shaped profile in its own local coordinates (XY plane)
l_profile = [
    (0, 0),
    (0, l_arm1_height),
    (l_arm1_length, l_arm1_height),
    (l_arm1_length, l_thickness),
    (l_arm2_length, l_thickness),
    (l_arm2_length, 0),
    (0, 0)
]

# The top face of the base block is at Z = base_height/2
# Place the L so its (0,0) is at the top-front-left corner of the base block
# base_min_x = -base_length/2, base_max_y = base_width/2
l_origin_x = -base_length/2
l_origin_y = base_width/2
l_origin_z = base_height/2

l_shape = (
    cq.Workplane("XY")
    .workplane(offset=l_origin_z)
    .transformed(offset=(l_origin_x, l_origin_y, 0))
    .polyline(l_profile)
    .close()
    .extrude(l_extrude)
)

# Fuse the L-shape to the base using .add (ensures a single solid result)
result = base.add(l_shape)

# Vertically center the entire structure by shifting down by half the base height
result = result.translate((0, 0, -base_height/2))

result.val().exportStl("MCTS_with_Const.stl")
