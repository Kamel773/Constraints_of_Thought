import cadquery as cq

# Dimensions in meters
outer_length = 0.06
outer_width = 0.06
height = 0.75
padding = 0.0045

inner_length = outer_length - 2 * padding
inner_width = outer_width - 2 * padding

# Create outer box
pipe = (
    cq.Workplane("XY")
    .rect(outer_length, outer_width)
    .extrude(height)
)

# Hollow out the pipe
pipe = (
    pipe.faces('>Z').workplane(offset=-height)
    .rect(inner_length, inner_width)
    .cutBlind(height)
)

# Export as STL
pipe.val().exportStl("ToT.stl")