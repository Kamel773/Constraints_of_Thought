import cadquery as cq

# Base rectangle parameters
base_length = 0.9375
base_width = 1.5
base_height = 0.375

# 'L'-shaped arm dimensions
l_arm_short = 0.234375  # Arm 1 length
l_arm_height = 0.328125 # Extrusion height of the 'L' feature
l_arm_long = base_length # Arm 2 length is same as the base length

# Start with the base block
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Construct the 'L'-shaped profile on the XY plane
# We'll sketch the 'L' shape starting at the lower-left corner of the top face of the base
# The 'L' arms: one along X (short), the other along Y (long)

l_profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(l_arm_short, 0)
    .lineTo(l_arm_short, l_arm_long)
    .lineTo(0, l_arm_long)
    .lineTo(0, l_arm_long - l_arm_short)
    .lineTo(l_arm_long - l_arm_short, l_arm_long - l_arm_short)
    .lineTo(l_arm_long - l_arm_short, 0)
    .close()
)

# Position the 'L' on top of the base, aligned with one corner
# The top face of the base is at Z = base_height
# We'll align the 'L' at the (minX, minY) corner of the base
l_block = (
    l_profile
    .workplane(offset=base_height)
    .extrude(l_arm_height)
)

# Combine base and 'L' block
result = base.union(l_block)

# Center the assembly vertically: translate by -base_height/2 in Z
result = result.translate((0, 0, -base_height / 2))

# Export as STL
result.val().exportStl("CoT_RS.stl")