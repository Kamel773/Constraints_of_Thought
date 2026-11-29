import cadquery as cq

# Parameters
outer_length = 1.5
outer_fillet = 0.157235
height = 0.655147
inner_length = 1.44759
inner_fillet = 0.13103

# 1. Sketch outer square with rounded corners
result = (
    cq.Workplane("XY")
    .rect(outer_length, outer_length)
    .extrude(height)
    .edges()
    .fillet(outer_fillet)
)

# 2. On top face, sketch inner square WITH FILLETED CORNERS, then cut through
# To make a filleted square in CadQuery, it's easier to use centerArcCorners=True and fillet after extrusion
cut = (
    cq.Workplane("XY")
    .rect(inner_length, inner_length)
    .extrude(height)
    .edges().fillet(inner_fillet)
)

# Align cut geometry with main result (on top face)
# Use cut to make through-cut in main result
result = result.cut(cut.translate((0, 0, height)))

# Center the object vertically
result = result.translate((0, 0, height / 2))

# Export as STL
result.val().exportStl("MCTS.stl")