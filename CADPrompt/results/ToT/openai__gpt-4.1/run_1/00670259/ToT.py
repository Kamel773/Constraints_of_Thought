import cadquery as cq

# Dimensions in meters
outer_length = 0.06
outer_width = 0.06
height = 0.75
padding = 0.0045

# Inner dimensions
inner_length = outer_length - 2 * padding
inner_width = outer_width - 2 * padding

# Create the outer rectangle
pipe = (
    cq.Workplane("XY")
    .rect(outer_length, outer_width)
    .rect(inner_length, inner_width)
    .extrude(height)
)

# Export as STL
pipe.val().exportStl("ToT.stl")