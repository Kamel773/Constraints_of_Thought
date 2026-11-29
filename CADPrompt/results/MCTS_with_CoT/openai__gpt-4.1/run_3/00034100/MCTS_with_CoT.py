import cadquery as cq

# Dimensions
length = 0.47368
width = 0.31579
height = 0.75
hole_diameter = 0.196206
hole_radius = hole_diameter / 2
hole_top_offset = 0.146132  # distance from block top to top of hole
slit_width = 0.007895
slit_depth = 0.196132

# 1. Create the rectangular block
result = cq.Workplane('XY').box(length, width, height)

# 2. Cut the central circular hole
# Block is centered at (0,0,0), so top is at z = +height/2
# Cylinder axis at center, hole top at (z = height/2 - hole_top_offset)
# The cylinder must start at (height/2 - hole_top_offset) and extend downward enough to go through the block
cylinder_extrude_depth = height  # more than enough to cut fully through
hole_top_z = height / 2 - hole_top_offset
result = result.faces('>Z').workplane(centerOption='CenterOfMass').center(0, 0).transformed(offset=(0, 0, -hole_top_offset)).hole(hole_diameter)

# 3. Cut the thin slit from hole to nearest short edge
# The slit starts at the top surface (z = +height/2), at the edge of the hole, and extends to the nearest short edge (width direction)
# The slit is centered along length (x=0), and runs from y = 0 (hole center) out to y = +width/2 (short edge)
# The slit depth is slit_depth, so it goes from z = height/2 down to z = height/2 - slit_depth
# We'll create a rectangular prism (slit) and cut it
slit_length = (width / 2) - hole_radius  # from hole edge to short edge
slit_center_y = hole_radius + slit_length / 2  # center of slit in y
slit_center_x = 0
slit_center_z = height / 2 - slit_depth / 2
slit = (cq.Workplane('XY')
        .center(slit_center_x, slit_center_y)
        .rect(slit_width, slit_length)
        .extrude(-slit_depth))
result = result.cut(slit)

result.val().exportStl("MCTS_with_CoT.stl")