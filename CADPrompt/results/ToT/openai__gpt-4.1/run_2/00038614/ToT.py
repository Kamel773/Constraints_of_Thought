import cadquery as cq

# Parameters
outer_length = 1.5
outer_width = 1.5
padding = 0.17649
height = 0.00265

# Calculate inner dimensions
inner_length = outer_length - 2 * padding
inner_width = outer_width - 2 * padding

# Create outer square
result = (
    cq.Workplane('XY')
    .rect(outer_length, outer_width)
    .extrude(height)
)

# Cut inner square to make a frame
result = (
    result
    .faces('>Z').workplane()
    .rect(inner_length, inner_width)
    .cutBlind(-height)
)

# Export to STL
result.val().exportStl("ToT.stl")