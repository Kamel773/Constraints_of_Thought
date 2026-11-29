import cadquery as cq
result = (
    cq.Workplane("XY")
    .circle(1.5 / 2)
    .extrude(0.113636)
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .hole(0.738636, depth=0.113636)
)
result.val().exportStl("MCTS_with_Const.stl")