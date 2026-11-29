import cadquery as cq

# Dimensions
length = 1.23418  # Length of the block
width = 0.617188  # Width (half the length)
height = 0.75     # Height of the block

cyl_diam = 0.380469    # Cylinder diameter
cyl_radius = cyl_diam / 2
cyl_height = 0.140625  # Cylinder height

padding = 0.118359     # Padding from block end to cylinder center

# Base block
lego_block = cq.Workplane("XY").box(length, width, height)

# Compute positions for the two cylinders (along the length)
center_y = 0  # Centered along Y (width)
z_cyl_base = -height / 2 - cyl_height / 2  # Bottom of block, cylinders below

# Cylinder centers along X (length)
cyl1_x = -length / 2 + padding + cyl_radius
cyl2_x =  length / 2 - padding - cyl_radius

# Both cylinders
cylinders = (
    cq.Workplane("XY")
    .center(cyl1_x, center_y)
    .circle(cyl_radius).extrude(cyl_height)
    .center(cyl2_x - cyl1_x, 0)
    .circle(cyl_radius).extrude(cyl_height)
)

# Move cylinders to the bottom of the block
cylinders = cylinders.translate((0, 0, z_cyl_base))

# Combine block and cylinders
result = lego_block.union(cylinders)

# Export to STL
result.val().exportStl("CoT.stl")
