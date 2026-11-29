import cadquery as cq
result = (
    cq.Workplane("XY")
   .rect(0.5, 0.75)
   .extrude(0.15)
   .faces("<Z")
   .workplane()
   .rect(0.5, 0.35)
   .extrude(0.15)
   .faces(">Z")
   .workplane(centerOption="CenterOfMass")
   .circle(0.1).extrude(-0.3, combine=True)
).val()
result.exportStl("MCTS_with_Const.stl")