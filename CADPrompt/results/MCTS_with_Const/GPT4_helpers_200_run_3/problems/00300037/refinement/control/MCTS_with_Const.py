import cadquery as cq

u_length = 0.75
u_width = 0.199115
u_thickness = 0.165929
leg_width = 0.126106
leg_height = u_width
opening_width = u_length - 2*leg_width
opening_height = u_width - 0.126106
square_w = 0.126106
square_h = 0.225664
overlap_x = 0.01
overlap_y = 0.01
bottom_y = -u_width/2
left_square_center_x = -u_length/2 + square_w/2 - overlap_x
left_square_center_y = bottom_y + square_h/2 - overlap_y
right_square_center_x = u_length/2 - square_w/2 + overlap_x
right_square_center_y = bottom_y + square_h/2 - overlap_y
u_outer = cq.Workplane("XY").rect(u_length, u_width).extrude(u_thickness)
u_inner = cq.Workplane("XY").rect(opening_width, opening_height).extrude(u_thickness)
u_shape = u_outer.cut(u_inner)
left_square = (
    cq.Workplane("XY")
    .center(left_square_center_x, left_square_center_y)
    .rect(square_w, square_h)
    .extrude(u_thickness)
)
right_square = (
    cq.Workplane("XY")
    .center(right_square_center_x, right_square_center_y)
    .rect(square_w, square_h)
    .extrude(u_thickness)
)
result = u_shape.union(left_square).union(right_square)
result.val().exportStl("MCTS_with_Const.stl")
