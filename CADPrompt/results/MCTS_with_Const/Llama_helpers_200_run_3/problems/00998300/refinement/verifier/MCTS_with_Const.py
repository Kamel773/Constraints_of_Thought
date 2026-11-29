import cadquery as cq
# Disagree with: top_face_dims, the original request does not specify a change in dimensions
result = (
    cq.Workplane('XY')
   .rect(0.036, 0.0135)
   .extrude(0.9)
   .faces('>Z').workplane(
        origin=(0, 0, 0.9 - 0.15)
    )
   .rect(0.24, 0.0135)
   .extrude(0.036)
).val()
result.exportStl("MCTS_with_Const.stl")