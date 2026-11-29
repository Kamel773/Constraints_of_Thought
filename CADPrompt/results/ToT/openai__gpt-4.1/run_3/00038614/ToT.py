import cadquery as cq

# Parameters
outer_length = 1.5
outer_width = 1.5
padding = 0.17649
height = 0.00265

# Calculate inner dimensions
inner_length = outer_length - 2 * padding
inner_width = outer_width - 2 * padding

# Create the outer square
frame = (
    cq.Workplane("XY")
    .rect(outer_length, outer_width)
    .rect(inner_length, inner_width)
    .extrude(height)
)

# Export to STL
frame.val().exportStl("ToT.stl")