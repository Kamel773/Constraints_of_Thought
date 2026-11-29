import cadquery as cq
import math
import numpy as np
side = 0.929516
tri_height = (math.sqrt(3)/2) * side
semi_d = 0.619677
semi_r = semi_d / 2
extrude_h = 0.3
yA = tri_height/3
xA = -side/2
xB = side/2
yB = yA
xC = 0
yC = -2*tri_height/3
wp = cq.Workplane('XY')
triangle = wp.polyline([(xA, yA), (xB, yB), (xC, yC)]).close()
semi_center_y = yC + semi_r
num_arc_pts = 60
angles = np.linspace(math.pi, 0, num_arc_pts)
arc_pts = [(xC + semi_r*math.cos(a), semi_center_y + semi_r*math.sin(a)) for a in angles]
flat_pts = [
    (xC - semi_r, semi_center_y),
    (xC + semi_r, semi_center_y)
]
# Ensure no duplicate points, and all points are 2D
eps = 1e-8
semi_pts = []
semi_pts.append((xC + semi_r, semi_center_y))
for pt in reversed(arc_pts):
    if abs(pt[0] - flat_pts[1][0]) > eps or abs(pt[1] - flat_pts[1][1]) > eps:
        semi_pts.append(pt)
semi_pts.append((xC - semi_r, semi_center_y))
cut_profile = cq.Workplane('XY').polyline(semi_pts).close()
solid = triangle.extrude(extrude_h)
cut_extrude = cut_profile.extrude(extrude_h + 0.01)
result = solid.cut(cut_extrude)
result.val().exportStl("MCTS_with_CoT.stl")