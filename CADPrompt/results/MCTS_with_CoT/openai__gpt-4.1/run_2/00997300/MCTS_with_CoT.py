import cadquery as cq
result = (
    cq.Workplane("XY")
    .circle(1.5 / 2).extrude(0.375)
    .faces("<Z").workplane(centerOption="CenterOfMass")
    .hole(0.1875)
    .faces("<Z").workplane(centerOption="CenterOfMass")
    .polarArray(0.24375, 0, 360, 3)
    .hole(0.1125)
)
result.val().exportStl("MCTS_with_CoT.stl")