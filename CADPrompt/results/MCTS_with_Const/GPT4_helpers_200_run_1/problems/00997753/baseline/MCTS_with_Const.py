import cadquery as cq
outer_side = 1.5
outer_fillet = 0.157235
height = 0.655147
inner_side = 1.44759
inner_fillet = 0.13103
result = (
    cq.Workplane("XY")
    .rect(outer_side, outer_side)
    .extrude(height)
    .edges()
    .fillet(outer_fillet)
)
result = result.translate((0, 0, height/2))
# Cut the inner square pocket with pre-applied fillet
inner_pocket = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(inner_side, inner_side)
    .extrude(height+0.2)
    .edges("|Z")
    .fillet(inner_fillet)
)
result = result.cut(inner_pocket.translate((0, 0, height/2+0.1)))
result.val().exportStl("MCTS_with_Const.stl")