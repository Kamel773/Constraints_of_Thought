import cadquery as cq
result = (
    cq.Workplane("XY")
    .rect(0.75, 0.5)
    .extrude(0.375)
    .faces("<Z")
    .workplane()
    .moveTo(0.75/2 - 0.5357/2, 0)
    .circle(0.5357/2)
    .extrude(-0.375, combine=True)
)
result.val().exportStl("MCTS_with_Const.stl")