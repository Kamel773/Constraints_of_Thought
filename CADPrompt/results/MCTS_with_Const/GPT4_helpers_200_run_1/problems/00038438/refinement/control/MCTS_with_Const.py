import cadquery as cq
import math
D1 = 0.375
D2 = 0.11438
H = 0.75
v1 = (D1/2, 0)
v2 = (0, D2/2)
v3 = (-D1/2, 0)
v4 = (0, -D2/2)
points = [v1, v2, v3, v4]
result = cq.Workplane("XY").polyline(points).close().extrude(H)
result.val().exportStl("MCTS_with_Const.stl")