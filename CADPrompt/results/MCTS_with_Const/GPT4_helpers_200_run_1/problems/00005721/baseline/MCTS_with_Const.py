import cadquery as cq
import math
base_length = 1.5
height = 0.73113
extrude_depth = 0.00472
ax = -base_length / 2
ay = 0
bx = base_length / 2
by = 0
k = 0.85
cx = ax + k * base_length
cy = height
ABx = bx - ax
ABy = by - ay
ACx = cx - ax
ACy = cy - ay

def angle_between(v1, v2):
    dot = v1[0] * v2[0] + v1[1] * v2[1]
    norm1 = math.hypot(v1[0], v1[1])
    norm2 = math.hypot(v2[0], v2[1])
    cos_theta = dot / (norm1 * norm2)
    cos_theta = max(-1, min(1, cos_theta))
    return math.degrees(math.acos(cos_theta))
angle_A = angle_between((ABx, ABy), (ACx, ACy))
pass
min_y = min(ay, by, cy)
max_y = max(ay, by, cy)
center_y = (min_y + max_y) / 2
ay -= center_y
by -= center_y
cy -= center_y
triangle_pts = [(ax, ay), (bx, by), (cx, cy)]
result = cq.Workplane('XY').polyline(triangle_pts + [triangle_pts[0]]).close().extrude(extrude_depth, both=True)
result.val().exportStl('MCTS_with_Const.stl')
