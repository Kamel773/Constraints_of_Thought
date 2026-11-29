import cadquery as cq

# Parameters
total_size = 1.5
outer_fillet = 0.157235
height = 0.655147
inner_size = 1.44759
inner_fillet = 0.13103

# Create the outer square with rounded corners
outer = (
    cq.Workplane("XY")
    .rect(total_size, total_size)
    .extrude(height)
    .edges("|Z")
    .fillet(outer_fillet)
)

# Cut the inner square (with fillet) on the top face
cutout = (
    cq.Workplane("XY")
    .rect(inner_size, inner_size)
    .extrude(height + 0.01)  # Ensure full cut
    .edges("|Z")
    .fillet(inner_fillet)
)

die = outer.cut(cutout)

# Center the object vertically (so its base is at z = -height/2, top at z = +height/2)
result = die.translate((0, 0, -height/2))

# Export as STL
cq.exporters.export(result, "CoT_RS.stl")
