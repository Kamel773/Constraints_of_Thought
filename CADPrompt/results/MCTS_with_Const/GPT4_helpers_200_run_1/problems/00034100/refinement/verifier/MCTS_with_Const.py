import cadquery as cq

# Block dimensions
length = 0.47368
width = 0.31579
height = 0.75

# Cylinder (hole) parameters
dia = 0.196206
hole_radius = dia / 2
hole_top_offset = 0.146132  # distance from top surface to top of block

# Slit parameters
slit_width = 0.007895
slit_depth = 0.196132

# Create the main block
block = cq.Workplane("XY").box(length, width, height, centered=(True, True, False))

# The hole's top is hole_top_offset below the block's top surface.
# The cylinder must be positioned so that its top face is at (height - hole_top_offset).
# Its center is (height - hole_top_offset) - (dia/2) above the base.
hole_center_z = height - hole_top_offset - hole_radius

# Cut the cylindrical hole (through the block)
block_with_hole = (
    block
    .faces(">Z")
    .workplane(origin=(0, 0, height))
    .transformed(offset=(0, 0, -hole_top_offset - hole_radius))
    .hole(dia, height)  # ensure it passes fully through
)

# Slit: from top of block, starting at the tangent of the hole, to the nearest short (+Y) edge
# The slit is a thin rectangle in Y, starting at the edge of the hole (+Y direction from center)
slit_length = (width / 2) - hole_radius  # from hole edge to short edge
# The center of the slit in Y is at (hole_radius + slit_length / 2)
slit_center_y = hole_radius + slit_length / 2
slit_center_x = 0
# The slit starts at the top surface (Z = height), and goes downward to depth slit_depth
slit = (
    cq.Workplane("XY")
    .center(slit_center_x, slit_center_y)
    .rect(slit_width, slit_length)
    .extrude(-slit_depth)
    .translate((0, 0, height))
)

# Subtract the slit from the block with the hole
result = block_with_hole.cut(slit)

# Export
result.val().exportStl("MCTS_with_Const.stl")
