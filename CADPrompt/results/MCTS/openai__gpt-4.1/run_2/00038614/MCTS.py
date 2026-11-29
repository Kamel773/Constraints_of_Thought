import cadquery as cq

# Parameters
outer_length = 1.5
outer_width = 1.5
inside_padding = 0.17649
height = 0.00265

# Calculate inner square dimensions
inner_length = outer_length - 2 * inside_padding
inner_width = outer_width - 2 * inside_padding

# Create the outer square profile
result = (
    cq.Workplane("XY")
    .rect(outer_length, outer_width)
    .rect(inner_length, inner_width)
    .extrude(height)
)

# Export as STL
result.val().exportStl("MCTS.stl")