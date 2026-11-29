import cadquery as cq
outer_side = 1.5
outer_fillet = 0.157235
height = 0.655147
inner_side = 1.44759
inner_fillet = 0.13103
# Create outer box with fillet
result = (
    cq.Workplane("XY")
    .rect(outer_side, outer_side)
    .extrude(height)
    .edges("|Z")
    .fillet(outer_fillet)
)
# Cut inner square pocket WITHOUT filleting, then fillet inner vertical edges if possible
result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .rect(inner_side, inner_side)
    .cutBlind(-height)
)
# Attempt to fillet inner vertical edges inside the pocket
inner_edges = result.faces("+Z").edges("|Z")
try:
    # Only fillet if enough edges found (should be 4 for a square pocket)
    if len(inner_edges) >= 4:
        result = result.edges(inner_edges).fillet(inner_fillet)
except Exception:
    pass
result = result.translate((0, 0, height/2))
result.val().exportStl("MCTS_with_Const.stl")