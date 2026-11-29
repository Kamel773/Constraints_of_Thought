import cadquery as cq
import math
base1 = 1.11043
top1 = 0.55953
height1 = 0.625913
width1 = 1.0011
base2 = 1.27908
top2 = 0.619642
height2 = 0.75
width2 = 0.201835
x0_1 = -base1/2
x1_1 = base1/2
x2_1 = top1/2
x3_1 = -top1/2
y0_1 = 0
y1_1 = 0
y2_1 = height1
y3_1 = height1
pts1 = [(x0_1, y0_1), (x1_1, y1_1), (x2_1, y2_1), (x3_1, y3_1)]
wp1 = cq.Workplane("XY")
prism1 = wp1.polyline(pts1).close().extrude(width1)
x0_2 = -base2/2
x1_2 = base2/2
x2_2 = top2/2
x3_2 = -top2/2
y0_2 = 0
y1_2 = 0
y2_2 = height2
y3_2 = height2
pts2 = [(x0_2, y0_2), (x1_2, y1_2), (x2_2, y2_2), (x3_2, y3_2)]
wp2 = cq.Workplane("XY")
prism2 = wp2.polyline(pts2).close().extrude(width2)
offset_x = base1/2 + base2/2
offset_z = 0
offset_y = 0
prism2_moved = prism2.translate((offset_x, offset_y, 0))
result = prism1.union(prism2_moved)
result.val().exportStl("MCTS_with_Const.stl")