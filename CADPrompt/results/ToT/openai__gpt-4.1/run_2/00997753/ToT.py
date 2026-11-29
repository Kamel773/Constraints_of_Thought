import cadquery as cq

# Parameters
overall_length = 1.5
overall_width = 1.5
corner_radius_outer = 0.157235
height = 0.655147

inner_length = 1.44759
inner_width = 1.44759
corner_radius_inner = 0.13103

# Create base square with rounded corners
result = (
    cq.Workplane("XY")
    .rect(overall_length, overall_width)
    .fillet(corner_radius_outer)
    .extrude(height)
)

# Create inner hollow square with rounded corners on top face
result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .rect(inner_length, inner_width)
    .fillet(corner_radius_inner)
    .cutBlind(-height)
)

# Center the object vertically
offset = height / 2
result = result.translate((0, 0, offset))

# Export as STL
result.val().exportStl("ToT.stl")