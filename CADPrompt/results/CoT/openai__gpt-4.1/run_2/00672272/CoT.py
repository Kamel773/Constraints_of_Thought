import cadquery as cq

# Dimensions
rect_length = 0.647727
rect_width = 0.051136
rect_height = 0.025568

square_length = rect_length / 16  # 0.040483
square_width = rect_width  # 0.051136
square_height = rect_height / 3  # 0.008523

# Base rectangle
base = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
    .extrude(rect_height)
)

# Positions for the two squares (centered on the short edges)
x_offset = (rect_length / 2) - (square_length / 2)
y_pos = 0  # centered in Y

square1 = (
    cq.Workplane("XY")
    .center(-x_offset, y_pos)
    .rect(square_length, square_width)
    .extrude(square_height)
)
square2 = (
    cq.Workplane("XY")
    .center(x_offset, y_pos)
    .rect(square_length, square_width)
    .extrude(square_height)
)

# Combine all parts
result = base.union(square1).union(square2)

# Export as STL
result.val().exportStl("CoT.stl")
