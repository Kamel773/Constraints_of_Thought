import cadquery as cq

u_length = 0.75
u_width = 0.199115
u_thickness = 0.05
extrude_height = 0.165929
square_w = 0.126106
square_h = 0.225664

overlap_y = 0.1 * square_h
square_z = 0

# Build outer U shape as a solid
outer = cq.Workplane("XY").rect(u_length, u_width).extrude(extrude_height)
# Cut out the inner pocket to make U arms
inner = cq.Workplane("XY").rect(u_length - 2 * u_thickness, u_width - u_thickness).extrude(extrude_height)
u_body = outer.cut(inner)

left_x = -u_length/2 + square_w/2
left_y = -u_width/2 - (square_h/2) + overlap_y
left_square = cq.Workplane("XY").center(left_x, left_y).rect(square_w, square_h).extrude(extrude_height)

right_x = u_length/2 - square_w/2
right_y = left_y
right_square = cq.Workplane("XY").center(right_x, right_y).rect(square_w, square_h).extrude(extrude_height)

result = u_body.union(left_square).union(right_square)
result.val().exportStl("MCTS_with_CoT.stl")