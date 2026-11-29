import cadquery as cq
result = (cq.Workplane("XY")
    .circle(0.75)
    .extrude(0.113636)
    .faces("<Z")
    .hole(0.369318, 0.113636)
    .fillet(0.01)
)
result.val().exportStl("MCTS_with_CoT.stl")