import cadquery as cq

# Rectangle dimensions
rect_length = 0.647727
rect_width = 0.051136
rect_height = 0.025568

# Square dimensions
square_length = rect_length / 16  # 0.040483
square_width = rect_width         # 0.051136
square_height = rect_height / 3   # 0.008523

# Start with the main rectangle
result = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
    .extrude(rect_height)
)

# Positions for the two squares (centered on each short edge)
square_y = 0  # centered along Y
square_x_offset = (rect_length / 2) - (square_length / 2)

# Add the first square on one short edge
result = (
    result
    .faces("<X")
    .workplane(centerOption="CenterOfBoundBox")
    .transformed(offset=(square_x_offset, 0, rect_height))
    .rect(square_length, square_width)
    .extrude(square_height)
)

# Add the second square on the opposite short edge
result = (
    result
    .faces(">X")
    .workplane(centerOption="CenterOfBoundBox")
    .transformed(offset=(square_x_offset, 0, rect_height))
    .rect(square_length, square_width)
    .extrude(square_height)
)

# Export the result
result.val().exportStl("CoT_RS.stl")
