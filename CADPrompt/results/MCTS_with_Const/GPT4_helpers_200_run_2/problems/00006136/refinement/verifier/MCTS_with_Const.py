import cadquery as cq
base = 1.04094
height = 0.465517
extrude_depth = 0.75
# Explicitly set the extrusion direction to Z+ to ensure full depth
triangle_pts = [(0,0), (base,0), (0,height)]
result = cq.Workplane("XY").polyline(triangle_pts).close().extrude(extrude_depth, both=False)
result.val().exportStl("MCTS_with_Const.stl")