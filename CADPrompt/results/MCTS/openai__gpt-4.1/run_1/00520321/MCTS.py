import cadquery as cq

# Dimensions
length = 1.23418
width = 0.617188
height = 0.75
cyl_diameter = 0.380469
cyl_radius = cyl_diameter / 2
cyl_height = 0.140625
cyl_padding = 0.118359

# Calculate positions for the two cylinders (centered along width, symmetric along length)
cyl_center_y = 0  # Centered along the width
# The x positions (along length) are:
# From the center, offset is (length/2 - cyl_padding - cyl_radius)
cyl_offset_x = (length / 2) - cyl_padding - cyl_radius
cyl_positions = [(-cyl_offset_x, cyl_center_y), (cyl_offset_x, cyl_center_y)]

# 1. Create the main rectangular prism (lego block body)
lego = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# 2. On the bottom face, create the two circles for the cylinders
lego = (
    lego.faces("-Z")
    .workplane()
    .pushPoints(cyl_positions)
    .circle(cyl_radius)
    .extrude(-cyl_height)
)

# Export as STL
lego.val().exportStl("MCTS.stl")