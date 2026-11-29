import cadquery as cq

# Dimensions for the outer prism
length = 1.0
width = 0.1
height = 1.25
extrude_amount = 0.02  # slight extra extrusion for the prism

# Dimensions for the hole
hole_length = 0.5
hole_width = width  # must match the prism's width
hole_height = 0.075
hole_bottom_padding = 0.25

# Create the base rectangular prism with a slight extra extrusion
prism = (
    cq.Workplane("XY")
    .box(length, width, height + extrude_amount)
)

# Center the hole in X and Y, and position in Z
hole_center_x = 0  # centered in X
hole_center_y = 0  # centered in Y (width axis)
hole_center_z = -height/2 + hole_bottom_padding + hole_height/2  # bottom padding from base

# Create the rectangular hole
hole = (
    cq.Workplane("XY")
    .transformed(offset=(hole_center_x, hole_center_y, hole_center_z))
    .box(hole_length, hole_width, hole_height)
)

# Cut the hole from the prism
result = prism.cut(hole)

# Slight translation for visualization (move up and forward)
final = result.translate((0.2, 0, 0.1))

# Export to STL
final.val().exportStl("ToT.stl")