import cadquery as cq

# Parameters
overall_length = 1.5
outer_width = 1.5
padding = 0.17649
height = 0.00265

# Calculate inner square size (subtract padding from both sides)
inner_length = overall_length - 2 * padding
inner_width = outer_width - 2 * padding

# Start with outer square
result = (
    cq.Workplane('XY')
    .rect(overall_length, outer_width)
    .rect(inner_length, inner_width)
    .extrude(height)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")