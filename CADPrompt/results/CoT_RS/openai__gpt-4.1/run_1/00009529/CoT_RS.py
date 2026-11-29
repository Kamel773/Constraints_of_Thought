import cadquery as cq

# Base rectangle parameters
rect_length = 1.5
rect_width = 0.55102
rect_height = 0.08347

# Right square parameters (larger)
right_sq_size = 0.438776
right_sq_height = 0.280162

# Left square parameters (smaller)
left_sq_size = 0.331633
left_sq_height = 0.127551

# Create base rectangle
rect = (
    cq.Workplane('XY')
    .rect(rect_length, rect_width)
    .extrude(rect_height)
)

# Calculate X positions for squares (attached to sides)
# Rectangle is centered at (0, 0), so edges are at +/- (rect_length / 2)
# Place squares flush with rectangle sides
right_sq_x = (rect_length / 2) + (right_sq_size / 2)
left_sq_x = -(rect_length / 2) - (left_sq_size / 2)

# Both squares are centered vertically with rectangle
sq_y = 0

# Place and extrude right square
right_square = (
    cq.Workplane('XY')
    .center(right_sq_x, sq_y)
    .rect(right_sq_size, right_sq_size)
    .extrude(right_sq_height)
)

# Place and extrude left square
left_square = (
    cq.Workplane('XY')
    .center(left_sq_x, sq_y)
    .rect(left_sq_size, left_sq_size)
    .extrude(left_sq_height)
)

# Combine all parts
assembly = rect.union(right_square).union(left_square)

# Export to STL
assembly.val().exportStl("CoT_RS.stl")