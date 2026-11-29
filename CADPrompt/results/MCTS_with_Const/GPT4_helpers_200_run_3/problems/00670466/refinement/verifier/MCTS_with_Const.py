import cadquery as cq
import math
base = 0.150756
height = 1.5
x1 = -base / 2
x2 = base / 2
y_base = 0
x3 = 0
y3 = height
triangle_pts = [
    (x1, y_base),
    (x2, y_base),
    (x3, y3)
]
tri = cq.Workplane("XY").polyline(triangle_pts).close()
result = tri.extrude(0.188445)
result.val().exportStl("MCTS_with_Const.stl")