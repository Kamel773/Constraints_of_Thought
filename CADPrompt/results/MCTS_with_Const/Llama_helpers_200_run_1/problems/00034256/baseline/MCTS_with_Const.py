import cadquery as cq
result = (
    cq.Workplane("XY")
   .rect(0.75, 0.3)
   .extrude(0.15)
   .faces("<Z")
   .rect(0.75, 0.3 + 0.45)
   .extrude(0.3)
   .union(
        cq.Workplane("XY")
       .rect(0.75, 0.3)
       .extrude(0.15)
    )
   .faces(">Z")
   .rect(0.75, 0.3)
   .extrude(0.3)
).val()
result.exportStl("MCTS_with_Const.stl")