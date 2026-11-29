import cadquery as cq
import math
base1 = 1.11043
top1 = 0.55953
height1 = 0.625913
width1 = 1.0011
delta1 = (base1 - top1) / 2
points1 = [(0, 0), (base1, 0), (base1 - delta1, height1), (delta1, height1)]
prism1 = cq.Workplane('XY').polyline(points1).close().extrude(width1)
base2 = 1.27908
top2 = 0.619642
height2 = 0.75
width2 = 0.201835
delta2 = (base2 - top2) / 2
points2 = [(0, 0), (base2, 0), (base2 - delta2, height2), (delta2, height2)]
prism2_profile = cq.Workplane('YZ').polyline(points2).close()
prism2 = prism2_profile.extrude(width2)
prism2 = prism2.translate((width1, 0, 0))
result = prism1.union(prism2)
result.val().exportStl('MCTS_with_Const.stl')