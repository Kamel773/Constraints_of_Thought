import cadquery as cq

# Base block dimensions
base_length = 0.9375
base_width = 1.5
base_height = 0.375

# L-shape arm dimensions
l_arm_length = 0.234375  # short arm (along X)
l_arm_height = 0.328125  # both arms have same thickness (along Y)
l_long_arm_length = base_length  # long arm (along X)

# 1. Create base block
result = cq.Workplane("XY").box(base_length, base_width, base_height, combine=True)

# 2. Construct L-shaped profile on top face, aligned to one corner
# We'll build the L in the XY plane, then extrude upwards.
# The corner chosen is the (-X, -Y) corner of the base block.

# The L-shape is defined as follows:
#  - Start at (0,0)
#  - Right by l_long_arm_length (long arm)
#  - Up by l_arm_height
#  - Left by (l_long_arm_length - l_arm_length)
#  - Up by (base_height - l_arm_height) [will be zero, to close the vertical]
#  - Left by l_arm_length
#  - Down by l_arm_height
#  - Right by (l_long_arm_length - l_arm_length)
#  - Down by (l_arm_height)
#  - Close
# But a simpler L is:
#  - Start at (0,0)
#  - Right by l_arm_length
#  - Up by l_arm_height
#  - Right by (l_long_arm_length - l_arm_length)
#  - Down by l_arm_height
#  - Left by (l_long_arm_length)
#  - Close

l_profile = (
    cq.Sketch()
    .polygon([
        (0, 0),
        (l_arm_length, 0),
        (l_arm_length, l_arm_height),
        (l_long_arm_length, l_arm_height),
        (l_long_arm_length, 0),
        (0, 0)
    ])
)

# Place L-shape on top face at (-X/2, -Y/2) corner
l_offset_x = -base_length / 2
l_offset_y = -base_width / 2
l_offset_z = base_height / 2

result = (
    result
    .faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .transformed(offset=(l_offset_x, l_offset_y, 0))
    .placeSketch(l_profile)
    .extrude(l_arm_height)
)

# 3. Center the shape vertically by translating +base_height/2 in Z
result = result.translate((0, 0, base_height / 2))

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
