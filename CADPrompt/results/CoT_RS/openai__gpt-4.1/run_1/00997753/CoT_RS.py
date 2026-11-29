import cadquery as cq

# Parameters
overall_size = 1.5
outer_fillet = 0.157235
height = 0.655147
inner_size = 1.44759
inner_fillet = 0.13103

# Start with the outer square with rounded corners
result = (
    cq.Workplane('XY')
    .rect(overall_size, overall_size)
    .extrude(height)
    .edges().fillet(outer_fillet)
)

# Cut the inner hollow (inner square with rounded corners)
# Create the inner cut as a separate solid, fillet its edges, then cut
inner_cut = (
    cq.Workplane('XY')
    .rect(inner_size, inner_size)
    .extrude(height + 0.01)  # Slightly more than height to ensure cut
    .edges().fillet(inner_fillet)
)

result = result.cut(inner_cut)

# Center the object vertically
result = result.translate((0, 0, height/2))

# Export as STL
result.val().exportStl("CoT_RS.stl")
