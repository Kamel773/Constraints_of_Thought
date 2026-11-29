import cadquery as cq; # Disagree with: top_face_dims, cylinder_height, step_height
# Create table top
table_top = cq.Workplane('XY').rect(1.20302, 0.55872).extrude(0.020134)
# Create leg
leg = cq.Workplane('XY').rect(0.060403, 0.060403).extrude(0.75)
# Position legs at each corner of the table top
result = table_top.union(leg.translate((1.20302/2 - 0.060403/2, 0.55872/2 - 0.060403/2, -0.75))).union(leg.translate((-1.20302/2 + 0.060403/2, 0.55872/2 - 0.060403/2, -0.75))).union(leg.translate((1.20302/2 - 0.060403/2, -0.55872/2 + 0.060403/2, -0.75))).union(leg.translate((-1.20302/2 + 0.060403/2, -0.55872/2 + 0.060403/2, -0.75)))
result.val().exportStl("MCTS_with_Const.stl")