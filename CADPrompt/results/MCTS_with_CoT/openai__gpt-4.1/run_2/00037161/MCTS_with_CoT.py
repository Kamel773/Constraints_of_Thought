import cadquery as cq
result = (
    cq.Workplane("XY")
    .rect(1.5, 1.5)
    .extrude(0.0255)
    .faces(">Z")
    .workplane()
    .center(0, 0)
    .rect(0.12, 0.24)
    .cutThruAll()
)
result.val().exportStl("MCTS_with_CoT.stl")