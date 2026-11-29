import cadquery as cq
import math
base1 = 1.11043
top1 = 0.55953
height1 = 0.625913
width1 = 1.0011
delta_x1 = (base1 - top1) / 2
pts1 = [
    (-base1/2, 0),
    (base1/2, 0),
    (top1/2, height1),
    (-top1/2, height1)
]
solid1 = cq.Workplane("XY").polyline(pts1).close().extrude(width1)
base2 = 1.27908
top2 = 0.619642
height2 = 0.75
width2 = 0.201835
delta_x2 = (base2 - top2) / 2
pts2 = [
    (-base2/2, 0),
    (base2/2, 0),
    (top2/2, height2),
    (-top2/2, height2)
]
solid2_profile = cq.Workplane("XY").polyline(pts2).close()
solid2 = solid2_profile.extrude(width2)
trans_x = 0
trans_y = height1
trans_z = width1 - width2
solid2_aligned = solid2.translate((trans_x, trans_y, trans_z))
result = solid1.union(solid2_aligned)
result.val().exportStl("MCTS_with_CoT.stl")