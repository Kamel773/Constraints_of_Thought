import cadquery as cq
result = (
    cq.Workplane("XY")
    .rect(0.75, 0.3)
    .extrude(0.15)
    .faces("<Z")
    .rect(0.75, 0.3 + 0.45)
    .extrude(0.45 - 0.15)
    .union(
        cq.Workplane("XY")
        .rect(0.75, 0.3)
        .extrude(0.15)
    )
)
result.val().exportStl("MCTS_with_Const.stl")