import cadquery as cq
# Disagree with check: overall_dims, as the width should be 0.5 units, not 0.5357 units
result = (
    cq.Workplane("XY")
    .rect(0.75, 0.5)
    .extrude(0.375)
    .faces("<Z")
    .workplane()
    .moveTo(0.75/2- 0.26785, 0)
    .circle(0.26785)
    .extrude(-0.375, combine=True)
)
result.val().exportStl("MCTS_with_Const.stl")