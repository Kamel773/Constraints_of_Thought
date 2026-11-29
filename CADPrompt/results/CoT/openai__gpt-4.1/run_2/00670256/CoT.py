import cadquery as cq

# Outer dimensions
outer_length = 0.1875
outer_width = 0.1875
height = 0.75
padding = 0.014063

# Inner dimensions
inner_length = outer_length - 2 * padding
inner_width = outer_width - 2 * padding

# Build the outer rectangular prism
pipe = (
    cq.Workplane("XY")
    .rect(outer_length, outer_width)
    .extrude(height)
)

# Hollow out the inside by cutting a smaller rectangle
pipe = (
    pipe.faces('>Z')
    .workplane(invert=True)
    .rect(inner_length, inner_width)
    .cutThruAll()
)

# Rotate 90 degrees around the x-axis
pipe = pipe.rotate((0, 0, 0), (1, 0, 0), 90)

# Export as STL
pipe.val().exportStl("CoT.stl")