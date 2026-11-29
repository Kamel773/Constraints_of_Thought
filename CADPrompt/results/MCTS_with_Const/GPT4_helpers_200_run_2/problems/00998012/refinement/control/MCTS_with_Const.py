import cadquery as cq

# Dimensions
base_length = 0.9375
base_width = 1.5
base_height = 0.375
l_arm_short = 0.234375
l_height = 0.328125
l_arm_long = base_length

# Create base block (centered at origin)
base = cq.Workplane("XY").box(base_length, base_width, base_height)

# Create the L-shaped profile as a closed wire
l_profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(l_arm_short, 0)
    .lineTo(l_arm_short, l_height - l_arm_short)
    .lineTo(l_arm_long, l_height - l_arm_short)
    .lineTo(l_arm_long, l_height)
    .lineTo(0, l_height)
    .close()
)

# Extrude the L-profile to make the L-shaped block
l_solid = l_profile.extrude(base_width)

# Position the L-shaped solid:
# - It sits on top of the base, so translate in Z by (base_height/2 + l_height/2)
# - It is aligned along the -X and -Y edge of the base (corner at (-base_length/2, -base_width/2))
l_x = -base_length/2
l_y = -base_width/2
l_z = base_height/2 + l_height/2
l_solid = l_solid.translate((l_x, l_y, l_z))

# Combine base and L block
result = base.union(l_solid)

# Center the result vertically by translating Z by base_height/2
result = result.translate((0, 0, base_height/2))

# Export
result.val().exportStl("MCTS_with_Const.stl")
