import cadquery as cq
base = 1.04094
height = 0.465517
triangle_pts = [(0, 0), (base, 0), (0, height)]
triangle = cq.Workplane("XY").polyline(triangle_pts).close()
result = triangle.extrude(0.75)
result.val().exportStl("MCTS_with_Const.stl")