import cadquery as cq

# Parameters
total_length = 1.5
outer_fillet = 0.157235
height = 0.655147
inner_length = 1.44759
inner_fillet = 0.13103

# Create the outer square with rounded corners
outer = (
    cq.Workplane("XY")
    .rect(total_length, total_length)
    .vertices()
    .fillet(outer_fillet)
    .extrude(height)
)

# Create the inner square on the top face and cut it out
inner = (
    outer.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .rect(inner_length, inner_length)
    .vertices()
    .fillet(inner_fillet)
    .cutBlind(-height)
)

# Center the object vertically
result = inner.translate((0, 0, height / 2))

# Export as STL
result.val().exportStl("ToT.stl")