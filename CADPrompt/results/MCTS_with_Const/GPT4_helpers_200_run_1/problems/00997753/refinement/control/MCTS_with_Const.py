import cadquery as cq
outer_side = 1.5
outer_fillet = 0.157235
height = 0.655147
inner_side = 1.44759
inner_fillet = 0.13103
outer = (
    cq.Workplane("XY")
    .rect(outer_side, outer_side)
    .extrude(height)
    .faces(">Z")
    .wires()
    .toPending()
    .edges()
    .fillet(outer_fillet)
)
outer = outer.translate((0, 0, height / 2))
inner = (
    cq.Workplane("XY")
    .rect(inner_side, inner_side)
    .extrude(height + 0.2)
    .faces(">Z")
    .wires()
    .toPending()
    .edges()
    .fillet(inner_fillet)
)
inner = inner.translate((0, 0, height / 2 + (height + 0.2) / 2))
result = outer.cut(inner)
result.val().exportStl("MCTS_with_Const.stl")