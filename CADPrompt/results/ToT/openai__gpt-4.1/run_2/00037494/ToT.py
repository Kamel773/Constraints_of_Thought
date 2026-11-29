import cadquery as cq

# Outer square dimensions
outer_size = 0.23077
extrude_len = 0.75
# Padding and inner square dimensions
padding = 0.023077
inner_size = outer_size - 2 * padding

# Create the outer square on the XZ plane and extrude along Y
outer = (
    cq.Workplane("XZ")
    .rect(outer_size, outer_size)
    .extrude(extrude_len, both=False)
)

# Create the inner square and cut it out by extruding negatively along Y
pipe = (
    outer.faces("<Y").workplane(centerOption='CenterOfBoundBox')
    .rect(inner_size, inner_size)
    .extrude(-extrude_len, both=False)
)

# Export as STL
pipe.val().exportStl("ToT.stl")