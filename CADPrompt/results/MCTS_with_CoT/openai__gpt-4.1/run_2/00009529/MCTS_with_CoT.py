import cadquery as cq

# Base rectangle parameters
rect_length = 1.5
rect_width = 0.55102
rect_height = 0.08347

# Right square parameters (larger)
right_sq_size = 0.438776
right_sq_height = 0.280162

# Left square parameters (smaller, 75% smaller area)
left_sq_size = 0.331633
left_sq_height = 0.127551

# Create the base rectangle
base = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
    .extrude(rect_height)
)

# Calculate rectangle corners (assuming center at (0,0))
rect_right_x = rect_length / 2
rect_left_x = -rect_length / 2
rect_center_y = 0

# Place larger square on the right edge, flush with right face
right_sq_origin_x = rect_right_x  # Square's left face flush to rectangle's right edge
right_sq_origin_y = 0  # Centered vertically with rectangle
right_sq_origin_z = 0  # Base at same Z as rectangle
right_square = (
    cq.Workplane("XY")
    .workplane(offset=0)
    .transformed(offset=(right_sq_origin_x, right_sq_origin_y, 0))
    .rect(right_sq_size, right_sq_size)
    .extrude(right_sq_height)
)

# Place smaller square on the left edge, flush with left face
left_sq_origin_x = rect_left_x  # Square's right face flush to rectangle's left edge
left_sq_origin_y = 0  # Centered vertically
left_sq_origin_z = 0  # Base at same Z as rectangle
# To make the right face flush, offset the square left by half its size
left_sq_center_x = left_sq_origin_x - left_sq_size/2
left_square = (
    cq.Workplane("XY")
    .workplane(offset=0)
    .transformed(offset=(left_sq_center_x + left_sq_size/2, left_sq_origin_y, 0))
    .rect(left_sq_size, left_sq_size)
    .extrude(left_sq_height)
)

# Union all parts together
result = base.union(right_square).union(left_square)

result.val().exportStl("MCTS_with_CoT.stl")