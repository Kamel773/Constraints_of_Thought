import cadquery as cq
rect_length = 1.5
rect_width = 0.55102
rect_height = 0.08347
right_sq_size = 0.438776
right_sq_height = 0.280162
left_sq_size = 0.331633
left_sq_height = 0.127551
rect = cq.Workplane('XY').box(rect_length, rect_width, rect_height)
right_sq_x = rect_length / 2 + right_sq_size / 2
right_sq_z = right_sq_height / 2
right_sq = (
    cq.Workplane('XY')
    .transformed(offset=(right_sq_x, 0, right_sq_z))
    .box(right_sq_size, right_sq_size, right_sq_height)
)
left_sq_x = -rect_length / 2 - left_sq_size / 2
left_sq_z = left_sq_height / 2
left_sq = (
    cq.Workplane('XY')
    .transformed(offset=(left_sq_x, 0, left_sq_z))
    .box(left_sq_size, left_sq_size, left_sq_height)
)
result = rect.union(right_sq).union(left_sq)
result.val().exportStl("MCTS_with_Const.stl")
