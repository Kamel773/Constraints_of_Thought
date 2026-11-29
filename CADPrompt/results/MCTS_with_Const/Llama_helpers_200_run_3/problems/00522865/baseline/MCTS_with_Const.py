import cadquery as cq
result = (
    cq.Workplane("XY")
    .rect(1.5, 1.2)
    .extrude(0.147638)
    .faces("<Z"
    ).rect(0.975, 0.675)
    .extrude(-0.11811)
    .add(
        cq.Workplane("XY")
        .rect(1.25274, 0.982742)
        .extrude(0.041339)
        .translate((0, 0, 0.147638))
    )
    .add(
        cq.Workplane("XY")
        .rect(0.059055, 0.11811)
        .extrude(0.088583)
        .translate((1.25274 / 2 - 0.390573 - 0.059055 / 2, 0.982742 / 2 - 0.314204 - 0.11811 / 2, 0.147638 + 0.041339))
    )
    .add(
        cq.Workplane("XY")
        .rect(0.059055, 0.11811)
        .extrude(0.088583)
        .translate((1.25274 / 2 + 0.390573 + 0.059055 / 2, 0.982742 / 2 + 0.314204 + 0.11811 / 2, 0.147638 + 0.041339))
    )
    .translate((0, 0, -0.073819))
)
result.val().exportStl("MCTS_with_Const.stl")