import cadquery as cq
import math
base = 1.5
height = 0.73113
depth = 0.00472
# To ensure obtuse scalene triangle, pick pt3 not at center and not equilateral
# Angle at pt3 will be obtuse if its X is close to one base vertex
# Place base from (-base/2, -height/2) to (base/2, -height/2)
pt1 = (-base/2, -height/2)
pt2 = (base/2, -height/2)
# Pick pt3 shifted toward pt2 for obtuse angle at pt3
pt3_x = base/2 - 0.2  # 0.55, not symmetric, for scalene
pt3 = (pt3_x, height/2)
# Center triangle in XY by shifting so centroid is at (0,0)
def centroid(p1, p2, p3):
    return ((p1[0]+p2[0]+p3[0])/3, (p1[1]+p2[1]+p3[1])/3)
cx, cy = centroid(pt1, pt2, pt3)
pt1c = (pt1[0]-cx, pt1[1]-cy)
pt2c = (pt2[0]-cx, pt2[1]-cy)
pt3c = (pt3[0]-cx, pt3[1]-cy)
triangle = cq.Workplane('XY').polyline([pt1c, pt2c, pt3c, pt1c]).close()
result = triangle.extrude(depth, both=True)
result.val().exportStl('MCTS_with_Const.stl')
