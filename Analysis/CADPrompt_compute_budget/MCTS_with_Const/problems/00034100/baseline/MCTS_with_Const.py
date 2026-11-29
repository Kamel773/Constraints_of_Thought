import cadquery as cq

# Dimensions
block_length = 0.47368
block_width = 0.31579
block_height = 0.75
hole_diameter = 0.196206
hole_radius = hole_diameter / 2
hole_top_offset = 0.146132
slit_width = 0.007895
slit_depth = 0.196132

# Create rectangular block, centered at origin
result = cq.Workplane("XY").box(block_length, block_width, block_height)

# Center coordinates for the cylindrical hole
center_x = 0
center_y = 0

# Z position for the top of the cylinder (distance below top face)
hole_top_z = (block_height / 2) - hole_top_offset

# The cylinder needs to pass from hole_top_z downward through the block, enough to go through
cylinder_extrude = block_height + 1  # large enough to cut through fully

# Cut the cylindrical hole
result = result.faces(">Z").workplane(centerOption="CenterOfMass").center(center_x, center_y).transformed(offset=(0,0,-hole_top_offset)).hole(hole_diameter, depth=cylinder_extrude)

# Slit: from top of hole to nearest short edge (width direction)
# The shortest distance is along Y (width), so slit extends from midpoint to one of the Y edges
# The slit is a thin rectangle, centered on the hole, extending from the hole edge to the +Y edge
slit_length = (block_width / 2) - hole_radius  # from hole edge to block edge
slit_x = 0
# Slit is aligned with Y axis; its center is halfway between hole edge and block edge
slit_y_center = (hole_radius + (block_width / 2)) / 2
# The slit rectangle will be drawn on the top face, starting at Z = block_height/2

# The slit should extend through entire height from top, but only to slit_depth
slit_thickness = slit_width
slit_height = slit_depth

# Make the slit as a box and cut it
slit = (
    cq.Workplane("XY")
    .center(slit_x, slit_y_center)
    .rect(slit_thickness, slit_length)
    .extrude(-slit_height)
    .translate((0,0,(block_height/2)))
)

result = result.cut(slit)

result.val().exportStl("MCTS_with_Const.stl")