import cadquery as cq
result = (
    cq.Workplane("XY")
    .rect(0.75, 0.3)
    .extrude(0.15)
    .faces("<Z")
    .rect(0.75, 0.75)
    .extrude(0.3)
    .edges().fillet(0.01)
)
result.val().exportStl("MCTS_with_Const.stl")