import cadquery as cq

# Dimensions
base_length = 0.9375      # X direction (length)
base_width = 1.5          # Y direction (width)
base_height = 0.375       # Z direction (height)

l_arm_length = 0.234375   # X direction (short arm length)
l_arm_height = 0.328125   # Y direction (short arm height)
l_long_arm_length = base_length   # X direction (long arm)
l_long_arm_height = l_arm_height  # Y direction (matches short arm's height)

# The L-shape will be extruded upwards (height not specified, assume same as l_arm_height for symmetry)
l_extrude_height = l_arm_height

# Create the base block, centered at origin
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Build the L-shape profile on the XY plane, positioned at a corner (let's pick the -X, -Y corner)
# The base block's bottom face is at Z=0; top face is at Z=base_height

# The corner position where the L-shape will be placed:
l_origin_x = -base_length / 2
l_origin_y = -base_width / 2
l_origin_z = base_height  # Place on top of the base block

# The L-shape profile points (relative to l_origin_x, l_origin_y):
# Start at (0, 0)
l_shape_pts = [
    (0, 0),
    (l_arm_length, 0),
    (l_arm_length, l_arm_height),
    (l_long_arm_length, l_arm_height),
    (l_long_arm_length, l_arm_height + l_arm_height),
    (0, l_arm_height + l_arm_height),
    (0, 0)
]

# The L-shape should have two arms:
#  - Horizontal arm: from (0,0) to (l_arm_length, 0) to (l_arm_length, l_arm_height)
#  - Vertical arm: from (l_arm_length, l_arm_height) to (l_long_arm_length, l_arm_height) to (l_long_arm_length, l_arm_height + l_arm_height) to (0, l_arm_height + l_arm_height)
# The height of both arms is l_arm_height

# To be precise, let's define the L-shape as a polygon:
l_shape_profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(l_arm_length, 0)
    .lineTo(l_arm_length, l_arm_height)
    .lineTo(l_long_arm_length, l_arm_height)
    .lineTo(l_long_arm_length, 2 * l_arm_height)
    .lineTo(0, 2 * l_arm_height)
    .close()
)

# Now, move the L-shape profile to the correct location on top of the base block
l_shape_profile = l_shape_profile.translate((l_origin_x, l_origin_y, l_origin_z))

# Extrude the L-shape upwards
l_shape = l_shape_profile.extrude(l_extrude_height)

# Combine the base and the L-shape
result = base.union(l_shape)

# Center the structure vertically by translating it down by half the base block's height
final_result = result.translate((0, 0, -base_height / 2))

# Export the result to STL
final_result.val().exportStl("MCTS.stl")