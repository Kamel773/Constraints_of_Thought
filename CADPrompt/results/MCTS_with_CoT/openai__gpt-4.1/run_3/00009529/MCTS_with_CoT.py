import cadquery as cq
# Base rectangle
length = 1.5
width = 0.55102
base_height = 0.08347
result = cq.Workplane("XY").rect(length, width).extrude(base_height)
# Right square (larger)
right_sq_size = 0.438776
right_sq_height = 0.280162
right_sq_center_x = (length / 2) + (right_sq_size / 2)
right_sq_center_y = 0
right_sq = (cq.Workplane("XY")
    .center(right_sq_center_x, right_sq_center_y)
    .rect(right_sq_size, right_sq_size)
    .extrude(right_sq_height))
result = result.union(right_sq)
# Left square (smaller)
left_sq_size = 0.331633
left_sq_height = 0.127551
left_sq_center_x = - (length / 2) - (left_sq_size / 2)
left_sq_center_y = 0
left_sq = (cq.Workplane("XY")
    .center(left_sq_center_x, left_sq_center_y)
    .rect(left_sq_size, left_sq_size)
    .extrude(left_sq_height))
result = result.union(left_sq)
result.val().exportStl("MCTS_with_CoT.stl")