import cadquery as cq

# Dimensions
U_length = 0.75               # X direction
U_width = 0.199115            # Y direction
U_thickness = 0.165929        # Z direction
leg_width = 0.126106          # Width of U's legs (and squares)
leg_length = 0.225664         # How far the legs extend (squares' Y size)

# Wall thickness of the U (let's use leg_width)
wall_thickness = leg_width

# 1. Create the U-shaped base
# Outer rectangle (extruded to solid first)
outer = cq.Workplane("XY").rect(U_length, U_width).extrude(U_thickness)
# Inner rectangle (to cut out the 'U' opening)
inner_length = U_length - 2 * wall_thickness
inner_width = U_width - leg_length
# Position the inner rectangle so that it creates the U opening at the bottom
inner = (cq.Workplane("XY")
    .center(0, (leg_length) / 2)
    .rect(inner_length, inner_width)
    .extrude(U_thickness)
)
# Combine: subtract inner from outer
u_shape = outer.cut(inner)

# 2. Create left square block (bottom left corner, overlapping U)
# The bottom left corner of the U is at (-U_length/2, -U_width/2)
left_square_center_x = -U_length/2 + leg_width/2
left_square_center_y = -U_width/2 - (leg_length - U_width)/2
left_square = (cq.Workplane("XY")
    .center(left_square_center_x, left_square_center_y)
    .rect(leg_width, leg_length)
    .extrude(U_thickness)
)

# 3. Create right square block (bottom right corner, overlapping U)
right_square_center_x = U_length/2 - leg_width/2
right_square_center_y = left_square_center_y
right_square = (cq.Workplane("XY")
    .center(right_square_center_x, right_square_center_y)
    .rect(leg_width, leg_length)
    .extrude(U_thickness)
)

# 4. Combine all features
result = u_shape.union(left_square).union(right_square)

# Export as STL
result.val().exportStl("MCTS.stl")