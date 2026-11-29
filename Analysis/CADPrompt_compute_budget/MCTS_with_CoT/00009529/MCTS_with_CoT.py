import cadquery as cq
# Dimensions
rect_length = 1.5
rect_width = 0.55102
rect_height = 0.08347
right_sq_size = 0.438776
right_sq_height = 0.280162
left_sq_size = 0.331633
left_sq_height = 0.127551
# Create base rectangle
result = cq.Workplane('XY').rect(rect_length, rect_width).extrude(rect_height)
# Place right square flush with right edge
right_sq_x = (rect_length / 2) - (right_sq_size / 2)
right_sq = (
    cq.Workplane('XY')
    .center(right_sq_x, 0)
    .rect(right_sq_size, right_sq_size)
    .extrude(right_sq_height)
)
result = result.union(right_sq)
# Place left square flush with left edge
left_sq_x = -(rect_length / 2) + (left_sq_size / 2)
left_sq = (
    cq.Workplane('XY')
    .center(left_sq_x, 0)
    .rect(left_sq_size, left_sq_size)
    .extrude(left_sq_height)
)
result = result.union(left_sq)
# Export to STL
result.val().exportStl("MCTS_with_CoT.stl")