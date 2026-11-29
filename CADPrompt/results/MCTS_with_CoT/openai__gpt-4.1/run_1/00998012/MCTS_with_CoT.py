import cadquery as cq

# Base rectangle dimensions
base_length = 0.9375
base_width = 1.5
base_height = 0.375

# L-shape dimensions
l_arm_short = 0.234375
l_arm_height = 0.328125
l_arm_long = base_length

# Create the base block
result = cq.Workplane("XY").rect(base_length, base_width).extrude(base_height)

# Create the L-shaped profile as a wire
# The "L" will be located at one corner (let's use the bottom left when viewing from above)
# Define points relative to (0,0):
# 0: (0, 0)
# 1: (l_arm_short, 0)
# 2: (l_arm_short, l_arm_height)
# 3: (l_arm_long, l_arm_height)
# 4: (l_arm_long, base_height)
# 5: (0, base_height)
# 6: (0, 0)

l_pts = [
    (0, 0),
    (l_arm_short, 0),
    (l_arm_short, l_arm_height),
    (l_arm_long, l_arm_height),
    (l_arm_long, 0),
    (0, 0)
]

# Position the L-shape on top of the base, aligned to one corner
l_offset_x = -base_length / 2
l_offset_y = -base_width / 2
l_offset_z = base_height

l_shape = (cq.Workplane("XY")
    .moveTo(l_pts[0][0], l_pts[0][1])
    .polyline(l_pts[1:])
    .close()
)

# Move the L-shape to the correct corner and onto the top face
l_shape = l_shape.translate((l_offset_x, l_offset_y, l_offset_z))

# Extrude the L-shape upward
l_shape = l_shape.extrude(l_arm_height)

# Combine base and L extension
result = result.union(l_shape)

# Center structure vertically by translating half the base block height upwards
result = result.translate((0, 0, base_height / 2))

result.val().exportStl("MCTS_with_CoT.stl")