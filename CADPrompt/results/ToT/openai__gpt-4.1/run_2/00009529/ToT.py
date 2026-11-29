import cadquery as cq

# Base rectangle parameters
length = 1.5
width = 0.55102
height = 0.08347

# Square on the right (larger)
sq_right_size = 0.438776
sq_right_height = 0.280162

# Square on the left (smaller, 75% smaller surface area)
sq_left_size = 0.331633
sq_left_height = 0.127551

# Create the base rectangle
result = cq.Workplane("XY").box(length, width, height)

# Compute positions for the squares
# For rectangle, center at (0,0,0)
# Right edge x position: +length/2
# Left edge x position: -length/2

# Place the right square, aligned at the right edge
right_sq_center_x = length/2 + sq_right_size/2  # Place square's left edge on rectangle's right edge
right_sq_center_y = 0
right_sq_center_z = (sq_right_height-height)/2  # So it sits on the rectangle top face

result = result.union(
    cq.Workplane("XY")
    .transformed(offset=(right_sq_center_x, right_sq_center_y, right_sq_center_z))
    .box(sq_right_size, sq_right_size, sq_right_height)
)

# Place the left square, aligned at the left edge
left_sq_center_x = -length/2 - sq_left_size/2  # Place square's right edge on rectangle's left edge
left_sq_center_y = 0
left_sq_center_z = (sq_left_height - height)/2  # Sits on the rectangle top face

result = result.union(
    cq.Workplane("XY")
    .transformed(offset=(left_sq_center_x, left_sq_center_y, left_sq_center_z))
    .box(sq_left_size, sq_left_size, sq_left_height)
)

# Export as STL
result.val().exportStl("ToT.stl")