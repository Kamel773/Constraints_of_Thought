import cadquery as cq

rect_length = 1.5
rect_width = 0.55102
rect_height = 0.08347

sq_right_side = 0.438776
sq_right_height = 0.280162

sq_left_side = 0.331633
sq_left_height = 0.127551

result = cq.Workplane("XY").rect(rect_length, rect_width).extrude(rect_height)

right_sq_x = rect_length / 2 + sq_right_side / 2
right_sq_y = 0

result = result.union(
    cq.Workplane("XY")
    .center(right_sq_x, right_sq_y)
    .rect(sq_right_side, sq_right_side)
    .extrude(sq_right_height)
)

left_sq_x = -rect_length / 2 - sq_left_side / 2
left_sq_y = 0

result = result.union(
    cq.Workplane("XY")
    .center(left_sq_x, left_sq_y)
    .rect(sq_left_side, sq_left_side)
    .extrude(sq_left_height)
)

result.val().exportStl("MCTS_with_Const.stl")
