import cadquery as cq
result = (
    cq.Workplane("XY")
    .rect(0.35, 0.05).extrude(0.725) # left column
    .union(
        cq.Workplane("XY")
        .rect(0.35, 0.05).translate((1.175, 0, 0)).extrude(0.725) # right column
    )
    .union(
        cq.Workplane("XY")
        .rect(1.175, 0.35).translate((0, -0.175, 0)).extrude(0.025) # horizontal section
    )
)
result.val().exportStl("MCTS_with_Const.stl")