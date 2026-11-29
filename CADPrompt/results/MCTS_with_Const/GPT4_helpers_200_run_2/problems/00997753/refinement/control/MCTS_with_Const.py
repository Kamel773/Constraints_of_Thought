import cadquery as cq
outer_side = 1.5
outer_fillet = 0.157235
height = 0.655147
inner_side = 1.44759
inner_fillet = 0.13103
vertical_shift = height / 2.0
outer = (
    cq.Workplane("XY")
    .rect(outer_side, outer_side)
    .extrude(height)
    .edges().fillet(outer_fillet)
)
cutout = (
    cq.Workplane("XY")
    .rect(inner_side, inner_side)
    .extrude(height + 0.01)
    .edges().fillet(inner_fillet)
)
cutout = cutout.translate((0, 0, vertical_shift))
result = outer.cut(cutout)
result = result.translate((0, 0, vertical_shift))
result.val().exportStl("MCTS_with_Const.stl")