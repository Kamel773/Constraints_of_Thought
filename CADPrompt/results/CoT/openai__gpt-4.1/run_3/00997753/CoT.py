import cadquery as cq

# Dimensions
outer_length = 1.5
outer_width = 1.5
outer_fillet = 0.157235
outer_height = 0.655147

inner_length = 1.44759
inner_width = 1.44759
inner_fillet = 0.13103
inner_extrude = -outer_height

# Create the outer square with rounded corners and extrude
mold = (
    cq.Workplane("XY")
    .rect(outer_length, outer_width)
    .extrude(outer_height)
    .edges().fillet(outer_fillet)
)

# Create the inner hollow on the top face
mold = (
    mold.faces(">Z")
        .workplane(centerOption="CenterOfBoundBox")
        .rect(inner_length, inner_width)
        .extrude(inner_extrude)
        .edges().fillet(inner_fillet)
)

# Center the mold in Z by translating downward by half its height
mold = mold.translate((0, 0, -outer_height / 2))

# Export as STL
mold.val().exportStl("CoT.stl")
