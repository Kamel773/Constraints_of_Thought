import cadquery as cq
import math
base_length = 1.5
height = 0.73113
extrude_depth = 0.00472
ax, ay = (-base_length / 2, 0)
bx, by = (base_length / 2, 0)
cx_offset = 0.55
cx = (cx_offset - 0.5) * base_length
cy = height
AB = math.hypot(bx - ax, by - ay)
BC = math.hypot(cx - bx, cy - by)
CA = math.hypot(ax - cx, ay - cy)

def law_of_cosines(a, b, c):
    return math.degrees(math.acos((b * b + c * c - a * a) / (2 * b * c)))
angle_A = law_of_cosines(AB, CA, BC)
angle_B = law_of_cosines(BC, AB, CA)
angle_C = law_of_cosines(CA, AB, BC)
pass
pass
centroid_x = (ax + bx + cx) / 3
centroid_y = (ay + by + cy) / 3
ax_c, ay_c = (ax - centroid_x, ay - centroid_y)
bx_c, by_c = (bx - centroid_x, by - centroid_y)
cx_c, cy_c = (cx - centroid_x, cy - centroid_y)
triangle_pts = [(ax_c, ay_c), (bx_c, by_c), (cx_c, cy_c)]
angles = [angle_A, angle_B, angle_C]
vertices = [(ax_c, ay_c), (bx_c, by_c), (cx_c, cy_c)]
obtuse_idx = angles.index(max(angles))
obtuse_pt = vertices[obtuse_idx]
angle_to_up = math.degrees(math.atan2(obtuse_pt[0], obtuse_pt[1]))
rot_rad = -math.atan2(obtuse_pt[0], obtuse_pt[1])

def rot(pt):
    x, y = pt
    xr = x * math.cos(rot_rad) - y * math.sin(rot_rad)
    yr = x * math.sin(rot_rad) + y * math.cos(rot_rad)
    return (xr, yr)
rotated_pts = [rot(pt) for pt in triangle_pts]
result = cq.Workplane('XY').polyline(rotated_pts + [rotated_pts[0]]).close().extrude(extrude_depth)
result.val().exportStl('MCTS_with_Const.stl')
