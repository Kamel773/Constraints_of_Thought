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
    .edges('|Z').fillet(outer_fillet)
)
# Cut inner square with fillet (adequate depth, fillet before cut, prevent too-small radius)
cut_face = (
    cq.Workplane("XY")
    .rect(inner_length, inner_length)
    .extrude(height + 0.02)
    .edges('|Z').fillet(inner_fillet)
)
result = result.cut(cut_face.translate((0,0,0.01)))
result = result.translate((0, 0, height/2))
result.val().exportStl("MCTS_with_Const.stl")