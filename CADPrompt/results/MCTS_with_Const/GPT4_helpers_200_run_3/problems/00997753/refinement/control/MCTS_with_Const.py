import cadquery as cq
outer_length = 1.5
outer_fillet = 0.157235
height = 0.655147
inner_length = 1.44759
inner_fillet = 0.13103
outer = (
    cq.Workplane("XY")
    .rect(outer_length, outer_length)
    .extrude(height)
    .edges('|Z').fillet(outer_fillet)
)
result = (
    outer.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .rect(inner_length, inner_length)
    .extrude(-height)
)
result = result.translate((0, 0, height/2))
result.val().exportStl("MCTS_with_Const.stl")