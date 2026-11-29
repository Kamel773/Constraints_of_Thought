import cadquery as cq

# Base rectangle parameters
length = 1.5
width = 0.55102
height = 0.08347

# Right square parameters
right_sq_size = 0.438776
right_sq_height = 0.280162

# Left square parameters (75% smaller surface area than right square)
left_sq_size = 0.331633  # sqrt((1-0.75) * right_sq_size**2)
left_sq_height = 0.127551  # half of right_sq_height

# Create the base rectangle
result = cq.Workplane("XY").box(length, width, height)

# Positioning: rectangle center is at (0,0,0), so left edge is at -length/2, right at +length/2
# Place left square so its face is flush with the left edge
left_sq_x = -length/2 - left_sq_size/2
left_sq_y = 0
left_sq_z = height/2 + left_sq_height/2  # Place on top of rectangle

left_square = (
    cq.Workplane("XY")
    .transformed(offset=(left_sq_x, left_sq_y, left_sq_z))
    .box(left_sq_size, left_sq_size, left_sq_height)
)

# Place right square so its face is flush with the right edge
right_sq_x = length/2 + right_sq_size/2
right_sq_y = 0
right_sq_z = height/2 + right_sq_height/2  # Place on top of rectangle

right_square = (
    cq.Workplane("XY")
    .transformed(offset=(right_sq_x, right_sq_y, right_sq_z))
    .box(right_sq_size, right_sq_size, right_sq_height)
)

# Combine all parts
result = result.union(left_square).union(right_square)

# Export to STL
result.val().exportStl("ToT.stl")