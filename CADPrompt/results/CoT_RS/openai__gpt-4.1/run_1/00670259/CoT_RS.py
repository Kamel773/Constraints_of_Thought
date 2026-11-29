import cadquery as cq

# Dimensions (in meters)
outer_length = 0.06
outer_width = 0.06
height = 0.75
padding = 0.0045

# Inner dimensions
inner_length = outer_length - 2 * padding
inner_width = outer_width - 2 * padding

# Create the outer box
pipe = (
    cq.Workplane("XY")
    .rect(outer_length, outer_width)
    .extrude(height)
)

# Create the inner hollow (the cutout)
pipe = (
    pipe
    .faces("<Z")
    .workplane()
    .rect(inner_length, inner_width)
    .cutBlind(height)
)

# Export the result
pipe.val().exportStl("CoT_RS.stl")