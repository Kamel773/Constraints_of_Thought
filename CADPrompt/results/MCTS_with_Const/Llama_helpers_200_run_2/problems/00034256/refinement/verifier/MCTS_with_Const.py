import cadquery as cq
result = (
    cq.Workplane("XY")
    .move(0.375, 0)
    .rect(0.75, 0.3)
    .extrude(0.15)
    .faces("<Z")
    .fillet(0.01)
    .union(
        cq.Workplane("XY")
            .move(-0.225, -0.225)
            .rect(1.2, 0.75)
            .extrude(0.3)
            .edges().fillet(0.01)
    )
)
result.val().exportStl("MCTS_with_Const.stl")