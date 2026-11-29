import cadquery as cq
result = (
    cq.Workplane('XY')
    .rect(0.35, 0.05).extrude(0.725)
    .union(
        cq.Workplane('XY').rect(0.35, 0.05).translate((0, 1.175, 0)).extrude(0.725)
    )
    .union(
        cq.Workplane('XY').rect(1.175, 0.35).translate((0, 0.05, 0)).extrude(0.025)
    )
    .fillet(0.01)
)
result.val().exportStl("MCTS_with_CoT.stl")