import cadquery as cq
outer_length = 1.5
outer_fillet = 0.157235
height = 0.655147
inner_length = 1.44759
inner_fillet = 0.13103
result = (
    cq.Workplane("XY")
    .rect(outer_length, outer_length)
    .extrude(height)
    .edges("|Z")
    .fillet(outer_fillet)
)
result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(inner_length, inner_length)
    .cutBlind(-height)
)
# Fillet only the appropriate edges of the inner cutout (its perimeter)
inner_face = result.faces("+Z")
inner_edges = inner_face.edges("<X or <Y")
result = inner_edges.fillet(inner_fillet)
result = result.translate((0, 0, height / 2))
result.val().exportStl("MCTS_with_CoT.stl")