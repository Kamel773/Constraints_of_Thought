import cadquery as cq

# Dimensions
outer_size = 0.23077
padding = 0.023077
inner_size = outer_size - 2 * padding
length = 0.75

# Create the outer square and extrude along Y
pipe = (
    cq.Workplane("XZ")
    .rect(outer_size, outer_size)
    .extrude(length, both=False)
)

# Create the inner square (hole) and cut it out by extruding in -Y direction
pipe = (
    pipe.faces("<Y")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(inner_size, inner_size)
    .extrude(-length)
)

# Export to STL
pipe.val().exportStl("ToT.stl")