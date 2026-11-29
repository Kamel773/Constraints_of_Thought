import cadquery as cq

# Dimensions
outer_length = 0.1875  # X
outer_width = 0.1875   # Y
height = 0.75         # Z
padding = 0.014063    # Internal padding on each side

# Inner dimensions
inner_length = outer_length - 2 * padding
inner_width = outer_width - 2 * padding

# Create the outer box
pipe = (
    cq.Workplane("XY")
    .box(outer_length, outer_width, height)
    # Hollow it out by subtracting the inner box
    .faces("+Z").workplane(centerOption="CenterOfMass")
    .rect(inner_length, inner_width, forConstruction=False)
    .cutBlind(-height)
)

# Rotate the pipe 90 degrees around the X axis
pipe = pipe.rotate((0, 0, 0), (1, 0, 0), 90)

# Export
pipe.val().exportStl("CoT.stl")
