import cadquery as cq

u_length = 0.75
u_width = 0.199115
u_thickness = 0.055
extrude_height = 0.165929
sq_w = 0.126106
sq_h = 0.225664

# Create outer rectangle for U-shape and immediately extrude to make a solid
outer = cq.Workplane("XY").rect(u_length, u_width).extrude(extrude_height)
# Create inner rectangle for the cutout (offset upwards) and extrude
inner_length = u_length - 2 * u_thickness
inner_width = u_width - u_thickness
inner_shift_y = u_thickness / 2
inner = cq.Workplane("XY").center(0, inner_shift_y).rect(inner_length, inner_width).extrude(extrude_height)
# Subtract inner solid from outer solid to make U-shaped solid
u_solid = outer.cut(inner)

# Squares positions: overlapping bottom left and bottom right corners
sq_overlap = 0.01  # slight overlap, positive value
sq_y = -u_width / 2 - sq_h / 2 + sq_overlap
sq_x_left = -u_length / 2 + sq_w / 2 - sq_overlap
sq_x_right = u_length / 2 - sq_w / 2 + sq_overlap
left_sq = cq.Workplane("XY").center(sq_x_left, sq_y).rect(sq_w, sq_h).extrude(extrude_height)
right_sq = cq.Workplane("XY").center(sq_x_right, sq_y).rect(sq_w, sq_h).extrude(extrude_height)

result = u_solid.union(left_sq).union(right_sq)

result.val().exportStl("MCTS_with_Const.stl")
