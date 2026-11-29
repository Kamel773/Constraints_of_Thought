import cadquery as cq

# Base rectangle dimensions
base_length = 0.9375
base_width = 1.5
base_height = 0.375

# L-shape dimensions
l_arm1_length = 0.234375  # Short arm (width of the L)
l_arm1_height = 0.328125  # Height of the short arm
l_arm2_length = base_length  # Long arm (length of the L)
l_thickness = l_arm1_length  # Both arms are the same thickness
l_extrude_height = 0.328125  # Same as l_arm1_height

# Create the base block
base = (
    cq.Workplane("XY")
    .box(base_length, base_width, base_height, centered=(True, True, False))
)

# Create the 'L' shape profile as a 2D sketch
# Start at the bottom-left corner (on top of the base block)
l_shape = (
    cq.Workplane("XY")
    .transformed(offset=(
        -base_length / 2,  # align with X min
        -base_width / 2,   # align with Y min
        base_height       # move up to top of base
    ))
    .moveTo(0, 0)
    .lineTo(l_arm2_length, 0)
    .lineTo(l_arm2_length, l_thickness)
    .lineTo(l_thickness, l_thickness)
    .lineTo(l_thickness, l_arm1_height)
    .lineTo(0, l_arm1_height)
    .close()
    .extrude(l_extrude_height)
)

# Combine the base and the L-shape
result = base.union(l_shape)

# Center the structure vertically by translating by half the base height (downwards)
result = result.translate((0, 0, -base_height / 2))

# Export to STL
result.val().exportStl("ToT.stl")