import cadquery as cq

# Main rectangle dimensions
rect_length = 0.647727
rect_width = 0.051136
rect_height = 0.025568

# Square dimensions
sq_length = rect_length / 16  # 0.040483
sq_width = rect_width        # 0.051136
sq_height = rect_height / 3  # 0.008523

# Create main rectangle (box)
main_body = cq.Workplane("XY").box(rect_length, rect_width, rect_height, centered=(True, True, False))

# Positions for the two squares (centered on short sides)
sq_y = 0  # center in Y
sq_x_offset = (rect_length / 2) - (sq_length / 2)

# Create the two squares
square1 = (
    cq.Workplane("XY")
    .transformed(offset=(sq_x_offset, sq_y, rect_height))
    .box(sq_length, sq_width, sq_height, centered=(True, True, False))
)
square2 = (
    cq.Workplane("XY")
    .transformed(offset=(-sq_x_offset, sq_y, rect_height))
    .box(sq_length, sq_width, sq_height, centered=(True, True, False))
)

# Combine all parts
result = main_body.union(square1).union(square2)

# Export to STL
result.val().exportStl("ToT.stl")