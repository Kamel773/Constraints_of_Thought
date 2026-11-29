import cadquery as cq
result = (
    cq.Workplane("XY")
    .rect(1.5, 1.2).extrude(0.147638)
    .faces("+Z").rect(0.975, 0.675).cutThruAll()
    .union(
        cq.Workplane("XY")
        .rect(1.25274, 0.982742).extrude(0.041339)
        .translate((0, 0, 0.147638))
    )
    .union(
        cq.Workplane("XY")
        .rect(0.059055, 0.11811).extrude(0.088583)
        .translate((0.390573 - 0.62637, 0.314204 - 0.49137, 0.147638 + 0.041339))
    )
    .union(
        cq.Workplane("XY")
        .rect(0.059055, 0.11811).extrude(0.088583)
        .translate((0.62637 - 0.390573, 0.49137 - 0.314204, 0.147638 + 0.041339))
    )
    .translate((0, 0, -0.073819))
)
result.val().exportStl("MCTS_with_Const.stl")