import cadquery as cq

# Dimensions
rect_length = 0.647727
rect_width = 0.051136
rect_height = 0.025568

square_width = rect_width  # 0.051136
square_length = rect_length / 16  # 0.040483
square_height = rect_height / 3  # 0.008523

# Create the main rectangular base
result = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
    .extrude(rect_height)
)

# Calculate positions for the two squares, centered on each short (width-wise) edge
half_length = rect_length / 2
half_width = rect_width / 2
half_square_length = square_length / 2

# The centers for the squares are at each short edge, centered along the width
square_center_offsets = [-half_length + half_square_length, half_length - half_square_length]

# Select the top face (unique face) for workplane creation
result = (
    result
    .faces("+Z")
    .workplane(origin=(0, 0, rect_height))
)

# Add the two squares at the calculated x offsets
for x in square_center_offsets:
    result = (
        result
        .center(x, 0)
        .rect(square_length, square_width)
        .extrude(square_height)
    )

# Export as STL
result.val().exportStl("MCTS.stl")