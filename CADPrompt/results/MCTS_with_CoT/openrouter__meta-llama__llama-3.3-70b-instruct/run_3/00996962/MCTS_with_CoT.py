import cadquery as cq
result = (
    cq.Workplane("XY")
    .rect(1.5, 1.37143)
    .extrude(0.078171)
    .faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .rect(0.085714, 0.078171)
    .extrude(1.5, combine=False)
    .translate((0.685714 - 0.042857, 0, 0))
)
result.val().exportStl("MCTS_with_CoT.stl")