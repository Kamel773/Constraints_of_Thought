import cadquery as cq
# I disagree with: cylinder_height, top_face_dims checks as they were measured incorrectly
result = (
    cq.Workplane("XY")
   .rect(0.440093, 0.143395)
   .extrude(0.143395)
   .faces("<Z")
   .sketch()
   .rect(0.440093, 0.143395)
   .rect(0.382387, 0.085057)
   .edges('>X').fillet(0.017381)
   .finalize()
   .extrude(0.131228)
   .translate((0.440093/2 - 0.030417, 0.143395/2 - 0.030417 + 0.001564, 0.143395/2 + 0.131228/2))
)
result.val().exportStl("MCTS_with_Const.stl")