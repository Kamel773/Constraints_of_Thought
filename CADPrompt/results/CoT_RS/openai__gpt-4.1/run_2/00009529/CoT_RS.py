import cadquery as cq

# Rectangle base parameters
rect_length = 1.5
rect_width = 0.55102
rect_height = 0.08347

# Right square (bigger)
sq_right_size = 0.438776
sq_right_height = 0.280162

# Left square (smaller)
sq_left_size = 0.331633
sq_left_height = 0.127551

# Start with base rectangle
base = cq.Workplane("XY").rect(rect_length, rect_width).extrude(rect_height)

# Calculate positions for squares (centered vertically on the rectangle)
right_x = rect_length / 2 + sq_right_size / 2
right_y = 0

left_x = -rect_length / 2 - sq_left_size / 2
left_y = 0

# Create right square
right_square = (
    cq.Workplane("XY")
    .center(right_x, right_y)
    .rect(sq_right_size, sq_right_size)
    .extrude(sq_right_height)
)

# Create left square
left_square = (
    cq.Workplane("XY")
    .center(left_x, left_y)
    .rect(sq_left_size, sq_left_size)
    .extrude(sq_left_height)
)

# Combine all parts
result = base.union(right_square).union(left_square)

# Export as STL
result.val().exportStl("CoT_RS.stl")
