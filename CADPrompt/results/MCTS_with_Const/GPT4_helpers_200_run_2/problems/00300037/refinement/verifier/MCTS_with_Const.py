import cadquery as cq

u_length = 0.75
u_width = 0.199115
u_height = 0.165929
u_wall = 0.055

outer_profile = (
    cq.Workplane('XY')
    .rect(u_length, u_width)
    .extrude(u_height)
)

slot_length = u_length - 2 * u_wall
slot_height = u_width - u_wall
slot_center_x = 0
slot_center_y = (u_wall) / 2

slot_profile = (
    cq.Workplane('XY')
    .center(slot_center_x, slot_center_y)
    .rect(slot_length, slot_height)
    .extrude(u_height + 0.01)
)

base = outer_profile.cut(slot_profile)

sq_w = 0.126106
sq_h = 0.225664
sq_z = u_height
sq_overlap = 0.012

y_bottom_of_u = -u_width / 2
sq_center_y = y_bottom_of_u + (sq_h / 2) - sq_overlap

left_sq_center_x = -u_length / 2 + (sq_w / 2) - sq_overlap
right_sq_center_x = u_length / 2 - (sq_w / 2) + sq_overlap

left_sq = (
    cq.Workplane('XY')
    .center(left_sq_center_x, sq_center_y)
    .rect(sq_w, sq_h)
    .extrude(sq_z)
)

right_sq = (
    cq.Workplane('XY')
    .center(right_sq_center_x, sq_center_y)
    .rect(sq_w, sq_h)
    .extrude(sq_z)
)

result = base.union(left_sq).union(right_sq)

result.val().exportStl("MCTS_with_Const.stl")
