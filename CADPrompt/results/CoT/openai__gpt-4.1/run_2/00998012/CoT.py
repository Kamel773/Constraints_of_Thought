import cadquery as cq

# Base rectangle dimensions
base_length = 0.9375
base_width = 1.5
base_height = 0.375

# L-shape arm dimensions
l_arm_short = 0.234375  # shorter arm (width)
l_arm_height = 0.328125 # height of shorter arm
l_arm_long = base_length  # long arm uses base rectangle's length
l_thickness = 0.1875  # Assume a reasonable thickness for the L arms

# Create the base block
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Build L-shaped profile as a wire on XY plane at Z=base_height
# The L is placed at one corner (let's use (-base_length/2, -base_width/2))
l_origin_x = -base_length/2
l_origin_y = -base_width/2

l_shape = (
    cq.Workplane("XY")
    .workplane(offset=base_height)
    .moveTo(l_origin_x, l_origin_y)
    .lineTo(l_origin_x + l_arm_short, l_origin_y)
    .lineTo(l_origin_x + l_arm_short, l_origin_y + l_arm_long)
    .lineTo(l_origin_x + l_thickness, l_origin_y + l_arm_long)
    .lineTo(l_origin_x + l_thickness, l_origin_y + l_arm_short)
    .lineTo(l_origin_x + l_arm_long, l_origin_y + l_arm_short)
    .lineTo(l_origin_x + l_arm_long, l_origin_y)
    .lineTo(l_origin_x, l_origin_y)
    .close()
)

# Extrude the L-shape up by l_arm_height
l_block = l_shape.extrude(l_arm_height)

# Combine base and L-block
result = base.union(l_block)

# Center the structure vertically by translating +base_height/2 in Z
result = result.translate((0, 0, base_height/2))

# Export
result.val().exportStl("CoT.stl")