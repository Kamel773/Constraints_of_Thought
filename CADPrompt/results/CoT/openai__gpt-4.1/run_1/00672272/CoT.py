import cadquery as cq

# Dimensions
rect_length = 0.647727
rect_width = 0.051136
rect_height = 0.025568

square_length = rect_length / 16  # 0.040483
square_width = rect_width         # 0.051136
square_height = rect_height / 3  # 0.008523

# Main rectangle
main = (
    cq.Workplane('XY')
    .rect(rect_length, rect_width)
    .extrude(rect_height)
)

# Positions for the small squares (centered on short edges)
square_y = 0  # centered in Y
square_x_offset = (rect_length / 2) - (square_length / 2)

# First square (positive X edge)
square1 = (
    cq.Workplane('XY')
    .workplane(offset=rect_height)
    .center(square_x_offset, square_y)
    .rect(square_length, square_width)
    .extrude(square_height)
)

# Second square (negative X edge)
square2 = (
    cq.Workplane('XY')
    .workplane(offset=rect_height)
    .center(-square_x_offset, square_y)
    .rect(square_length, square_width)
    .extrude(square_height)
)

# Combine all parts
result = main.union(square1).union(square2)

# Export to STL
result.val().exportStl("CoT.stl")
