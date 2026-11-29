import cadquery as cq

# Dimensions
outer_length = 0.1875
outer_width = 0.1875
height = 0.75
padding = 0.014063

inner_length = outer_length - 2 * padding
inner_width = outer_width - 2 * padding

# Build outer box
result = (
    cq.Workplane("XY")
    .box(outer_length, outer_width, height)
    # Hollow out the inside
    .faces("+Z").workplane(centerOption="CenterOfBoundBox")
    .rect(inner_length, inner_width)
    .cutBlind(-height)
    # Rotate 90 degrees around x-axis
    .rotate((0,0,0), (1,0,0), 90)
)

# Export to STL
result.val().exportStl("ToT.stl")