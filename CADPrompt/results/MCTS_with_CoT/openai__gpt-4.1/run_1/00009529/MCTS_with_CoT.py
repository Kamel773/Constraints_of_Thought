import cadquery as cq

# Dimensions
rect_length = 1.5
rect_width = 0.55102
rect_height = 0.08347

right_sq_size = 0.438776
right_sq_height = 0.280162

left_sq_size = 0.331633
left_sq_height = 0.127551

# Base rectangle (centered at origin)
result = cq.Workplane('XY').rect(rect_length, rect_width).extrude(rect_height)

# Left square: align left edge of square with left edge of rectangle, center vertically
left_x = -rect_length / 2 + left_sq_size / 2
left_y = 0
left_z = rect_height
left_sq = (cq.Workplane('XY')
    .workplane(offset=left_z)
    .center(left_x, left_y)
    .rect(left_sq_size, left_sq_size)
    .extrude(left_sq_height))

result = result.union(left_sq)

# Right square: align right edge of square with right edge of rectangle, center vertically
right_x = rect_length / 2 - right_sq_size / 2
right_y = 0
right_z = rect_height
right_sq = (cq.Workplane('XY')
    .workplane(offset=right_z)
    .center(right_x, right_y)
    .rect(right_sq_size, right_sq_size)
    .extrude(right_sq_height))

result = result.union(right_sq)

result.val().exportStl("MCTS_with_CoT.stl")