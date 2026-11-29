import cadquery as cq

# Base rectangle
length = 1.5
width = 0.55102
rect_height = 0.08347
base = cq.Workplane('XY').box(length, width, rect_height)

# Right square (larger)
sq_right_size = 0.438776
sq_right_height = 0.280162
right_square = (
    cq.Workplane('XY')
    .workplane(offset=rect_height/2) # Move to top face of rectangle
    .transformed(offset=(length/2 + sq_right_size/2, 0, 0))
    .box(sq_right_size, sq_right_size, sq_right_height)
)

# Left square (smaller, 75% less area than right square)
sq_left_size = 0.331633
sq_left_height = 0.127551
left_square = (
    cq.Workplane('XY')
    .workplane(offset=rect_height/2)
    .transformed(offset=(-length/2 - sq_left_size/2, 0, 0))
    .box(sq_left_size, sq_left_size, sq_left_height)
)

# Combine all parts
result = base.union(right_square).union(left_square)

# Export to STL
result.val().exportStl('CoT.stl')