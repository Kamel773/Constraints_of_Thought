import cadquery as cq

u_length = 0.75
u_width = 0.199115
u_thickness = 0.165929
leg_width = 0.126106
u_inner_gap = u_length - 2 * leg_width

wp = cq.Workplane("XY")
left_leg = wp.rect(leg_width, u_width).extrude(u_thickness).translate((-(u_length/2 - leg_width/2), 0, 0))
right_leg = wp.rect(leg_width, u_width).extrude(u_thickness).translate(((u_length/2 - leg_width/2), 0, 0))
bottom_bar = wp.rect(u_inner_gap, leg_width).extrude(u_thickness).translate((0, -(u_width/2 - leg_width/2), 0))

u_profile = left_leg.union(right_leg).union(bottom_bar)

sq_left_w = 0.126106
sq_left_h = 0.225664
sq_right_w = 0.126106
sq_right_h = 0.225664

left_sq_center_x = -(u_length/2 - sq_left_w/2 + 0.01)
left_sq_center_y = -(u_width/2 - sq_left_h/2 + 0.01)

right_sq_center_x = (u_length/2 - sq_right_w/2 + 0.01)
right_sq_center_y = -(u_width/2 - sq_right_h/2 + 0.01)

left_square = cq.Workplane("XY").center(left_sq_center_x, left_sq_center_y).rect(sq_left_w, sq_left_h).extrude(u_thickness)
right_square = cq.Workplane("XY").center(right_sq_center_x, right_sq_center_y).rect(sq_right_w, sq_right_h).extrude(u_thickness)

result = u_profile.union(left_square).union(right_square)

result.val().exportStl("MCTS_with_CoT.stl")