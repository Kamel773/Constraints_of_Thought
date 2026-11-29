import cadquery as cq
from math import cos, radians

# Parameters
horiz_length = 0.024896
curve_length = 0.752339
extrude_depth = 0.018672
track_width = 0.018
curve_height = 0.22
straight_vert_length = 0.10

wp = cq.Workplane('XY')

# Base points
p0 = (0, 0)
p1 = (horiz_length, 0)

# Spline for curved vertical section
curve_steps = 4
curve_pts = []
for i in range(1, curve_steps + 1):
    t = i / curve_steps
    x = p1[0] + curve_height * (1 - cos(radians(90 * t)))
    y = p1[1] + curve_length * t
    curve_pts.append((x, y))

# End of curved vertical, start of straight vertical
p2 = (curve_pts[-1][0], curve_pts[-1][1] + straight_vert_length)
p3 = (p2[0] - track_width, p2[1])
p4 = (curve_pts[-1][0] - track_width, curve_pts[-1][1])

# Build offset (left side) spline, mirrored horizontally
curve_pts_rev = []
for pt in reversed(curve_pts):
    curve_pts_rev.append((pt[0] - track_width, pt[1]))

p5 = (p1[0] - track_width, p1[1])

# Build the profile
sk = (
    wp.moveTo(*p0)
    .lineTo(*p1)
    .spline(curve_pts)
    .lineTo(*p2)
    .lineTo(*p3)
    .lineTo(*p4)
    .spline(curve_pts_rev)
    .lineTo(*p5)
    .close()
)

result = sk.extrude(extrude_depth)
result.val().exportStl("MCTS_with_Const.stl")
