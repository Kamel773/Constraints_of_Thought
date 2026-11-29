import cadquery as cq
result = (
    cq.Workplane("XY")
  .rect(0.875, 0.15)
  .extrude(1.5)
  .edges('>Z or <Z').fillet(0.05)
  .faces("<Z")
  .hole(0.075)
  .faces('>Z').hole(0.075)
)
result.val().exportStl("MCTS_with_Const.stl")