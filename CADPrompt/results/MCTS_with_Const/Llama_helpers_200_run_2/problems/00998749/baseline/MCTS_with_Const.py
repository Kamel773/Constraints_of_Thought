import cadquery as cq
result = (
    cq.Workplane("XY")
   .rect(0.440093, 0.143395)
   .extrude(0.143395)
   .faces("<Z")
   .fillet(0.017381)
   .translate((0.440093/2 - 0.030417, 0.143395/2 - 0.030417 + 0.001564, 0.143395/2))
)
result.val().exportStl("MCTS_with_Const.stl")