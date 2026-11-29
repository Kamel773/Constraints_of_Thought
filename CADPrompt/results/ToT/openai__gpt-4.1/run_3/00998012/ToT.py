import cadquery as cq

# Base block dimensions
base_length = 0.9375
base_width = 1.5
base_height = 0.375

# L-shape dimensions
l_short_arm_length = 0.234375  # along X direction
l_short_arm_height = 0.328125  # extrusion height
l_long_arm_length = base_length  # along Y direction
l_arm_width = 0.234375  # thickness of arms

# Create base block, centered on XY
base = (
    cq.Workplane("XY")
    .box(base_length, base_width, base_height, centered=[True, True, False])
)

# Create L-shape profile on XY, bottom left at (-(base_length/2), -(base_width/2), base_height)
l_x0 = -base_length/2
l_y0 = -base_width/2

# L profile points (counterclockwise, starting at corner)
l_shape = [
    (l_x0, l_y0),
    (l_x0 + l_short_arm_length, l_y0),
    (l_x0 + l_short_arm_length, l_y0 + l_arm_width),
    (l_x0 + l_long_arm_length, l_y0 + l_arm_width),
    (l_x0 + l_long_arm_length, l_y0 + l_arm_width + l_arm_width),
    (l_x0, l_y0 + l_arm_width + l_arm_width),
]

# Create and extrude the L-shape
l_block = (
    cq.Workplane("XY")
    .workplane(offset=base_height)
    .polyline(l_shape)
    .close()
    .extrude(l_short_arm_height)
)

# Combine base and L-block
result = base.union(l_block)

# Center the structure vertically
result = result.translate((0, 0, base_height/2))

# Export to STL
result.val().exportStl("ToT.stl")