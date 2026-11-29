import cadquery as cq
import math
base_length = 1.5
height = 0.73113
extrude_depth = 0.00472
ax = -base_length / 2
ay = 0
bx = base_length / 2
by = 0
# For a scalene obtuse triangle, let C be offset so angle at A is obtuse, and side lengths are all different
# Let's pick a point C not at midpoint, and not equilateral nor isosceles
# Place C at (d, height), where d is not zero
# Try d = -0.3*base_length for a clearly scalene, obtuse triangle
cx = ax + 0.3 * base_length
cy = height
# Center triangle vertically
min_y = min(ay, by, cy)
max_y = max(ay, by, cy)
center_y = (min_y + max_y) / 2
ay -= center_y
by -= center_y
cy -= center_y
triangle_pts = [(ax, ay), (bx, by), (cx, cy)]
# Orient so obtuse angle faces upwards: if necessary, rotate so largest angle is at the top
# Find the largest angle

def angle_between(v1, v2):
    dot = v1[0] * v2[0] + v1[1] * v2[1]
    norm1 = math.hypot(v1[0], v1[1])
    norm2 = math.hypot(v2[0], v2[1])
    cos_theta = dot / (norm1 * norm2)
    cos_theta = max(-1, min(1, cos_theta))
    return math.degrees(math.acos(cos_theta))
# Compute angles at each vertex
A = (ax, ay)
B = (bx, by)
C = (cx, cy)
angles = []
# Angle at A
AB = (B[0] - A[0], B[1] - A[1])
AC = (C[0] - A[0], C[1] - A[1])
angle_A = angle_between(AB, AC)
angles.append(angle_A)
# Angle at B
BA = (A[0] - B[0], A[1] - B[1])
BC = (C[0] - B[0], C[1] - B[1])
angle_B = angle_between(BA, BC)
angles.append(angle_B)
# Angle at C
CA = (A[0] - C[0], A[1] - C[1])
CB = (B[0] - C[0], B[1] - C[1])
angle_C = angle_between(CA, CB)
angles.append(angle_C)
# Find index of largest angle (obtuse)
max_angle_idx = angles.index(max(angles))
# Arrange so obtuse angle is at the top (positive Y)
# If not, rotate triangle so max_angle_idx point is at highest Y
points = [A, B, C]
ys = [p[1] for p in points]
if max_angle_idx != ys.index(max(ys)):
    # Rotate points so obtuse angle is at top
    # Find how many rotations needed
    rot = (ys.index(max(ys)) - max_angle_idx) % 3
    points = points[rot:] + points[:rot]
triangle_pts = points
# Build model
result = cq.Workplane('XY').polyline(triangle_pts + [triangle_pts[0]]).close().extrude(extrude_depth, both=True)
result.val().exportStl('MCTS_with_Const.stl')
