import cadquery as cq
result = (
    cq.Workplane("XY")
   .rect(0.083333, 0.475)
   .extrude(0.475)
   .faces("<Z").workplane()
   .rect(0.083333, 0.416667).extrude(0.475)
   .faces(">Z").workplane()
   .hole(0.06875)
).val().exportStl("MCTS_with_Const.stl")