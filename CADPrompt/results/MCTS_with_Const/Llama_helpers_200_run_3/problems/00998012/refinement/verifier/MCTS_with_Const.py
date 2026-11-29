import cadquery as cq
# Disagree with: overall_dims, top_face_dims, step_height
result = (
    cq.Workplane("XY")
   .rect(0.9375, 1.5)
   .extrude(0.375)
   .faces(">Z")
   .workplane()
   .moveTo(0, 0)
   .line(0.234375, 0).line(0, 0.328125)
   .line(-0.9375, 0)
   .close()
   .extrude(0.328125)
   .translate((0, 0, -0.1875))
)
result.val().exportStl("MCTS_with_Const.stl")