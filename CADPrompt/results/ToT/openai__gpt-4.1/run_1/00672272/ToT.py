import cadquery as cq

# Rectangle main body dimensions
rect_length = 0.647727
rect_width = 0.051136
rect_height = 0.025568

# Small square dimensions
square_width = rect_width
square_length = rect_length / 16  # ≈ 0.040483
square_height = rect_height / 3   # ≈ 0.008523

# Create the main rectangle (centered at origin)
main_body = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
    .extrude(rect_height)
)

# Calculate center positions for the squares on short edges
overhang_x = (rect_length / 2) - (square_length / 2)
square_y = 0  # Centered along Y
square_z = rect_height  # Place on top surface

# First small square (one short edge)
square1 = (
    cq.Workplane("XY")
    .rect(square_length, square_width)
    .extrude(square_height)
    .translate((overhang_x, square_y, square_z))
)

# Second small square (opposite short edge)
square2 = (
    cq.Workplane("XY")
    .rect(square_length, square_width)
    .extrude(square_height)
    .translate((-overhang_x, square_y, square_z))
)

# Combine all parts
result = main_body.union(square1).union(square2)

# Export as STL
result.val().exportStl("ToT.stl")