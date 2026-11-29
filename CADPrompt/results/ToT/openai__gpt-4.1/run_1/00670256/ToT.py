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
    .box(outer_length, outer_width, height, centered=(True, True, False))
    # Hollow it out
    .faces(">Z").workplane(invert=True)
    .rect(inner_length, inner_width, centered=True)
    .cutBlind(-height)
    # Rotate 90 deg about X
    .rotate((0,0,0), (1,0,0), 90)
)

# Export to STL
pipe.val().exportStl("ToT.stl")