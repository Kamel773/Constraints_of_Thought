import cadquery as cq

# Dimensions
length = 0.47368
width = 0.31579
height = 0.75

# Hole (cylinder) specs
hole_diam = 0.196206
hole_radius = hole_diam / 2.0
top_offset = 0.146132  # distance from top face to top of hole

# Slit specs
slit_width = 0.007895
slit_depth = 0.196132  # from top surface down

# Create the main block
block = cq.Workplane("XY").box(length, width, height)

# The block is centered at (0,0,0). Top face is at Z = +height/2.
# The top of the hole (cylinder) starts at Z = (height/2) - top_offset
# The hole must go fully through the block (down to bottom face at Z = -height/2).
# So, the depth is (height - top_offset)

hole_start_z = (height/2) - top_offset
hole_depth = height - top_offset + 0.01  # add a little extra to guarantee through cut

# Create the through hole at the center of the block, starting at the correct Z
block_with_hole = (
    block.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .transformed(offset=(0, 0, -top_offset))
    .hole(hole_diam, depth=hole_depth)
)

# Now, create the slit: from the top of the circular hole to the nearest short edge (i.e., in Y)
# The slit goes from the edge of the hole (centered at (0,0)) toward the +Y (edge at width/2)
# The slit rectangle's length = (width/2) - hole_radius
# It starts at the edge of the hole, extends to the edge of the block
slit_length = (width / 2) - hole_radius + 0.001  # +0.001 to guarantee cut to edge
slit_center_y = hole_radius + slit_length / 2  # center of rectangle in Y

# The slit is cut down from the top face, to a depth of slit_depth
slit = (
    cq.Workplane("XY")
    .center(0, slit_center_y)
    .rect(slit_width, slit_length)
    .extrude(-slit_depth)
)

# Subtract the slit from the block with hole
result = block_with_hole.cut(slit)

result.val().exportStl("MCTS_with_Const.stl")
