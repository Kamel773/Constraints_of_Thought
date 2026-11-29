import cadquery as cq
# Disagree with check: top_face_dims
result = (
    cq.Workplane("XZ")
  .rect(0.23077, 0.23077)
  .extrude(0.75)
    - (
        cq.Workplane("XZ")
      .rect(0.18462, 0.18462)
      .extrude(-0.75)
    )
).val()
result.exportStl("MCTS_with_Const.stl")