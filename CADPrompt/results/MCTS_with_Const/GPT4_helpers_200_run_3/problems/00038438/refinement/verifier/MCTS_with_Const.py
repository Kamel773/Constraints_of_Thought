import cadquery as cq
import math
length = 0.375
width = 0.11438
lx = length / 2
wy = width / 2
pts = [(0, wy), (lx, 0), (0, -wy), (-lx, 0)]
wp = cq.Workplane("XY").polyline(pts).close()
result = wp.extrude(0.75)
result.val().exportStl("MCTS_with_Const.stl")