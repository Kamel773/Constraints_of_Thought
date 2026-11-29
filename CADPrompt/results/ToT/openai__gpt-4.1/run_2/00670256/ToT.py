import cadquery as cq

# Dimensions
outer_length = 0.1875
outer_width = 0.1875
height = 0.75
padding = 0.014063
inner_length = outer_length - 2 * padding
inner_width = outer_width - 2 * padding

# Create the outer box
pipe = (
    cq.Workplane("XY")
    .rect(outer_length, outer_width)
    .extrude(height)
)
# Hollow out the inside
pipe = (
    pipe.faces("<Z")
    .workplane()
    .rect(inner_length, inner_width)
    .cutBlind(height)
)
# Rotate 90 degrees around x-axis
pipe = pipe.rotate((0,0,0), (1,0,0), 90)

# Export as STL
pipe.val().exportStl("ToT.stl")