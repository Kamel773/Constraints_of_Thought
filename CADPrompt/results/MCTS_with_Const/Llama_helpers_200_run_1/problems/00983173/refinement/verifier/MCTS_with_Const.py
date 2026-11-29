import cadquery as cq
result = (
    cq.Workplane("XY")
    .rect(1.3125, 1.3125).extrude(0.0625)
    .faces("<Z").hole(
        0.025, 0.0625
    ).hole(
        0.025, 0.0625, (-0.65625, -0.65625)
    ).hole(
        0.025, 0.0625, (-0.65625, 0.65625)
    ).hole(
        0.025, 0.0625, (0.65625, -0.65625)
    ).hole(
        0.025, 0.0625, (0.65625, 0.65625)
    )
    .union(
        cq.Workplane("XY").circle(0.5).extrude(0.6875)
        .cut(cq.Workplane("XY").circle(0.46875).extrude(0.6875))
    )
    .translate((0, 0, 0.03125))
)
result.val().exportStl("MCTS_with_Const.stl")