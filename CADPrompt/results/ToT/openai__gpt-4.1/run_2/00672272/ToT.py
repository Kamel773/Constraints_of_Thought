import cadquery as cq

# Dimensions
rect_length = 0.647727
rect_width = 0.051136
rect_height = 0.025568

square_length = rect_length / 16  # 0.040483
square_width = rect_width         # 0.051136
square_height = rect_height / 3  # 0.008523

# Main rectangle
result = cq.Workplane("XY").box(rect_length, rect_width, rect_height, centered=(True, True, False))

# Positions of the small squares (centered on each short edge)
offset_x = (rect_length / 2) - (square_length / 2)
offset_z = rect_height  # on top face

# First square (positive X side)
square1 = (
    cq.Workplane("XY")
    .transformed(offset=(offset_x, 0, offset_z))
    .box(square_length, square_width, square_height, centered=(True, True, False))
)

# Second square (negative X side)
square2 = (
    cq.Workplane("XY")
    .transformed(offset=(-offset_x, 0, offset_z))
    .box(square_length, square_width, square_height, centered=(True, True, False))
)

# Combine all parts
final_result = result.union(square1).union(square2)

# Export the result as STL
final_result.val().exportStl("ToT.stl")