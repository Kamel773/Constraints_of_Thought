import cadquery as cq

# Dimensions
given_length = 0.647727  # main rectangle length
width = 0.051136         # main rectangle width (also square width)
height = 0.025568        # extrusion height of main rectangle

square_length = given_length / 16.0  # 0.040483 approx
square_height = height / 3.0         # 0.008523 approx

# Create main body
result = (
    cq.Workplane("XY")
    .rect(given_length, width)
    .extrude(height)
)

# Calculate positions for the small squares (on the center of each short edge)
offset_x = (given_length / 2.0) - (square_length / 2.0)

# First square on one short edge
result = (
    result.union(
        cq.Workplane("XY")
        .translate((offset_x, 0, height))
        .rect(square_length, width)
        .extrude(square_height)
    )
)

# Second square on the opposite short edge
result = (
    result.union(
        cq.Workplane("XY")
        .translate((-offset_x, 0, height))
        .rect(square_length, width)
        .extrude(square_height)
    )
)

# Export as STL
result.val().exportStl("MCTS.stl")