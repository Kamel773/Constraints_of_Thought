import cadquery as cq

# Dimensions in meters
outer_width = 0.06
outer_length = 0.06
height = 0.75
padding = 0.0045

# Inner dimensions
inner_width = outer_width - 2 * padding
inner_length = outer_length - 2 * padding

# Create the outer box
pipe = (
    cq.Workplane('XY')
    .rect(outer_width, outer_length)
    .extrude(height)
)
# Hollow out the box to make the pipe
pipe = (
    pipe.faces('>Z').workplane(offset=-height)
    .rect(inner_width, inner_length)
    .cutBlind(height)
)

# Export to STL
pipe.val().exportStl("CoT_RS.stl")