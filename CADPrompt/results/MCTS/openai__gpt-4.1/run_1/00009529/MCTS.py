import cadquery as cq

# Base rectangle parameters
rect_length = 1.5
rect_width = 0.55102
rect_height = 0.08347

# Right square parameters (larger)
square_right_size = 0.438776
square_right_height = 0.280162

# Left square parameters (smaller)
square_left_size = 0.331633
square_left_height = 0.127551

# Build the base rectangle
base = cq.Workplane("XY").rect(rect_length, rect_width).extrude(rect_height)

# Position for left square: center of left edge
left_x = -rect_length / 2 - square_left_size / 2
left_y = 0
# Place left square flush with the left edge and bottom of base
left_square = (
    cq.Workplane("XY")
    .transformed(offset=(left_x, left_y, 0))
    .rect(square_left_size, square_left_size)
    .extrude(square_left_height)
)

# Position for right square: center of right edge
right_x = rect_length / 2 + square_right_size / 2
right_y = 0
# Place right square flush with the right edge and bottom of base
right_square = (
    cq.Workplane("XY")
    .transformed(offset=(right_x, right_y, 0))
    .rect(square_right_size, square_right_size)
    .extrude(square_right_height)
)

# Combine all parts
result = base.union(left_square).union(right_square)

# Export as STL
result.val().exportStl("MCTS.stl")