import cadquery as cq

# Dimensions
rect_length = 0.647727
rect_width = 0.051136
rect_height = 0.025568

sq_length = rect_length / 16  # 0.040483
sq_width = rect_width         # 0.051136
sq_height = rect_height / 3   # 0.008523

# Create the base rectangle
base = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
    .extrude(rect_height)
)

# Helper positions for the small squares
square_y = 0  # centered on width
square_x_offset = (rect_length / 2) - (sq_length / 2)

# Create the two small squares
squares = (
    cq.Workplane("XY")
    .rect(sq_length, sq_width)
    .extrude(sq_height)
    .translate((square_x_offset, 0, rect_height))
    .union(
        cq.Workplane("XY")
        .rect(sq_length, sq_width)
        .extrude(sq_height)
        .translate((-square_x_offset, 0, rect_height))
    )
)

# Combine base and squares
result = base.union(squares)

# Export to STL
result.val().exportStl("CoT.stl")
