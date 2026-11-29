import cadquery as cq

# Base rectangle dimensions
rect_length = 1.5
rect_width = 0.55102
rect_height = 0.08347

# Right square dimensions
sq_right_side = 0.438776
sq_right_height = 0.280162

# Left square dimensions
sq_left_side = 0.331633
sq_left_height = 0.127551

# Create base rectangle
result = cq.Workplane("XY").rect(rect_length, rect_width).extrude(rect_height)

# Right square: flush with right edge, centered vertically, sits on top of rectangle
right_sq_x = rect_length / 2 + sq_right_side / 2
right_sq_y = 0
right_sq_z = rect_height
right_sq = (
    cq.Workplane("XY")
    .center(right_sq_x, right_sq_y)
    .rect(sq_right_side, sq_right_side)
    .extrude(sq_right_height)
)

# Left square: flush with left edge, centered vertically, sits on top of rectangle
left_sq_x = -rect_length / 2 - sq_left_side / 2
left_sq_y = 0
left_sq_z = rect_height
left_sq = (
    cq.Workplane("XY")
    .center(left_sq_x, left_sq_y)
    .rect(sq_left_side, sq_left_side)
    .extrude(sq_left_height)
)

# Union the squares with the base rectangle
result = result.union(right_sq)
result = result.union(left_sq)

result.val().exportStl("MCTS_with_Const.stl")
