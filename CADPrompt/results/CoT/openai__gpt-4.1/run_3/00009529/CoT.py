import cadquery as cq

# Base rectangle parameters
rect_length = 1.5
rect_width = 0.55102
rect_height = 0.08347

# Square on right
sq_right_size = 0.438776  # side length
sq_right_height = 0.280162

# Square on left
sq_left_size = 0.331633  # side length
sq_left_height = 0.127551

# Start with base rectangle
base = cq.Workplane("XY").rect(rect_length, rect_width).extrude(rect_height)

# Right square: attach to right edge, centered in Y and on top of base
right_x = rect_length / 2 + sq_right_size / 2
right_y = 0  # centered vertically
right_z = rect_height  # place on top surface
right_sq = (
    cq.Workplane("XY")
    .center(right_x, right_y)
    .rect(sq_right_size, sq_right_size)
    .extrude(sq_right_height)
)

# Left square: attach to left edge, centered in Y and on top of base
left_x = -rect_length / 2 - sq_left_size / 2
left_y = 0
left_z = rect_height  # place on top surface
left_sq = (
    cq.Workplane("XY")
    .center(left_x, left_y)
    .rect(sq_left_size, sq_left_size)
    .extrude(sq_left_height)
)

# Combine all solids
result = base.union(right_sq).union(left_sq)

# Export to STL
result.val().exportStl("CoT.stl")
