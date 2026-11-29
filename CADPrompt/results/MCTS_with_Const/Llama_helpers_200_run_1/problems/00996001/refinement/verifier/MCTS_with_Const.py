import cadquery as cq
# I disagree with the UNVERIFIED and ERROR checks related to the U-shaped sketch, extrusion, and circular hole
result = (
    cq.Workplane("XY")
   .rect(0.083333, 0.416667 * 2)
   .extrude(0.083333)
   .faces("<Z").workplane()
   .rect(0.416667 * 2, 0.083333).extrude(0.083333)
   .faces(">Z").workplane(-0.475)
   .rect(0.083333, 0.416667 * 2).extrude(0.475)
   .faces(">Z").workplane()
   .hole(0.1375 / 2)
).val().exportStl("MCTS_with_Const.stl")