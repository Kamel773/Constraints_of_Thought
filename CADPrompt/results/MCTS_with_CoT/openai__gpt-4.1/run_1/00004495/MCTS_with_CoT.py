import cadquery as cq
result = (
    cq.Workplane("XY")
    .circle(0.85714 / 2)
    .extrude(0.75)
    .faces("<Z").workplane(centerOption="CenterOfMass")
    .hole(0.535714)
)
result.val().exportStl("MCTS_with_CoT.stl")