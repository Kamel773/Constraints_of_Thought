import cadquery as cq
from math import sqrt, pi, cos, sin

side = 0.929516
triangle_height = sqrt(3) / 2 * side
diam = 0.619677
radius = diam / 2

p0 = (0, 0)
angle1 = pi / 3
angle2 = -pi / 3
p1 = (side * sin(angle1), -side * cos(angle1))
p2 = (side * sin(angle2), -side * cos(angle2))

num_arc_points = 64
arc_pts = []
for i in range(num_arc_points + 1):
    theta = pi + (i / num_arc_points) * pi
    x = p0[0] + radius * cos(theta)
    y = p0[1] + radius * sin(theta)
    arc_pts.append((x, y))

profile_pts = []
profile_pts.append(p1)
profile_pts.append(p0)
profile_pts.extend(arc_pts)
profile_pts.append(p2)
profile_pts.append(p1)

# Use a single wire and extrude directly
result = cq.Workplane("XY").polyline(profile_pts).close().extrude(0.3)
result.val().exportStl("MCTS_with_Const.stl")