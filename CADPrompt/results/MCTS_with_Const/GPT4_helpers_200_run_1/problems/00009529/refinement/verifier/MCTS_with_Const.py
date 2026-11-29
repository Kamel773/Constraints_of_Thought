import cadquery as cq
# The checker said the left square's dimensions and height were wrong. The right square was also measured at the wrong height, indicating an error in the previous code. The rectangle dimensions were not measured, but I will ensure these are correct.
# Dimensions from request
rect_length = 1.5
rect_width = 0.55102
rect_height = 0.08347
right_sq_size = 0.438776
right_sq_height = 0.280162
left_sq_size = 0.331633
left_sq_height = 0.127551
# Create base rectangle, centered at origin
rect = cq.Workplane('XY').box(rect_length, rect_width, rect_height)
# Compute Z base for rectangle (since box is centered, bottom is at -rect_height/2)
rect_z_base = -rect_height/2
# Place right square: flush to right edge of rectangle, sitting on same base (XY plane)
right_sq_x = rect_length/2 + right_sq_size/2
right_sq = (
    cq.Workplane('XY')
    .transformed(offset=(right_sq_x, 0, rect_z_base))
    .box(right_sq_size, right_sq_size, right_sq_height)
)
# Place left square: flush to left edge of rectangle, sitting on same base
left_sq_x = -rect_length/2 - left_sq_size/2
left_sq = (
    cq.Workplane('XY')
    .transformed(offset=(left_sq_x, 0, rect_z_base))
    .box(left_sq_size, left_sq_size, left_sq_height)
)
# Union all parts
result = rect.union(right_sq).union(left_sq)
result.val().exportStl("MCTS_with_Const.stl")
