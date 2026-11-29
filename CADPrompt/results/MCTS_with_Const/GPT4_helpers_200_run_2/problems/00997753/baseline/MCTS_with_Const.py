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
    .edges("|Z")
    .fillet(outer_fillet)
)
# Create inner cavity as a filleted square prism, then cut from outer
inner = (
    cq.Workplane("XY")
    .rect(inner_side, inner_side)
    .extrude(height + 0.1)
    .edges("|Z")
    .fillet(inner_fillet)
    .translate((0, 0, height/2))
)
result = outer.cut(inner)
result = result.translate((0, 0, vertical_shift))
result.val().exportStl("MCTS_with_Const.stl")