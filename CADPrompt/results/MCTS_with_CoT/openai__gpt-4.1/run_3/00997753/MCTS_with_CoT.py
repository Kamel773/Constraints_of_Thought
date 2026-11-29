import cadquery as cq
outer_size = 1.5
outer_fillet = 0.157235
inner_size = 1.44759
inner_fillet = 0.13103
height = 0.655147
outer = (
    cq.Workplane("XY")
    .rect(outer_size, outer_size)
    .extrude(height)
    .edges("|Z")
    .fillet(outer_fillet)
)
inner_cut = (
    cq.Workplane("XY")
    .rect(inner_size, inner_size)
    .extrude(height + 1e-3) # ensure through-cut
    .edges("|Z")
    .fillet(inner_fillet)
    .translate((0,0,height/2))
)
result = outer.cut(inner_cut)
result = result.translate((0,0,height/2))
result.val().exportStl("MCTS_with_CoT.stl")