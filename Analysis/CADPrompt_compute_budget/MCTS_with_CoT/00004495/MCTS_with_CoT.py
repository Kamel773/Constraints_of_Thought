import cadquery as cq
result = (
    cq.Workplane("XY")
    .circle(0.85714 / 2)
    .extrude(0.75)
    .faces("<Z")
    .workplane()
    .hole(0.535714, 0.75)
)
result.val().exportStl("MCTS_with_CoT.stl")