import cadquery as cq

# Parameters
outer_length = 1.5
outer_width = 1.5  # The shape is square, so length == width
inside_padding = 0.17649
extrude_height = 0.00265

# Calculate inner square side
inner_side = outer_length - 2 * inside_padding

# Start with the outer square
result = (
    cq.Workplane("XY")
    .rect(outer_length, outer_width)
    .rect(inner_side, inner_side)
    .extrude(extrude_height)
)

# Export the result as STL
result.val().exportStl("MCTS.stl")