import cadquery as cq
result = (
    cq.Workplane("XY")
   .rect(0.036, 0.0135)
   .extrude(0.9)
   .faces("<Z")
   .workplane(offset=-0.75)
   .rect(0.24, 0.0135)
   .extrude(0.036, combine=True)
).val()
result.exportStl("MCTS_with_Const.stl")