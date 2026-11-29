import cadquery as cq
from math import cos, sin, radians

# Parameters
horiz_length = 0.024896
curve_length = 0.752339
extrude_depth = 0.018672
track_width = 0.018  # thickness of the 'L' leg
curve_height = 0.22  # how far the curve 'bows' out (adjustable)
straight_vert_length = 0.10  # length of straight vertical after the curve

# Start sketch on XY
wp = cq.Workplane('XY')

# Define points for L-profile
# Start at origin
p0 = (0, 0)
# Horizontal short segment
dx = horiz_length
p1 = (p0[0] + dx, p0[1])

# Spline curve for vertical section (slightly curved)
# We'll define a few points for the spline, with the final point at curve_length vertically
curve_steps = 4
curve_pts = []
for i in range(1, curve_steps + 1):
    t = i / curve_steps
    x = p1[0] + curve_height * (1 - cos(radians(90 * t)))
    y = p1[1] + curve_length * t
    curve_pts.append((x, y))

# Straight vertical up after curve
p2 = (curve_pts[-1][0], curve_pts[-1][1] + straight_vert_length)

# Define thickness by offsetting to the left
# Go left by 'track_width' from p2
p3 = (p2[0] - track_width, p2[1])
# Go down parallel to vertical to end of curve
p4 = (curve_pts[-1][0] - track_width, curve_pts[-1][1])
# Mirror the spline curve with offset
curve_pts_rev = []
for pt in reversed(curve_pts):
    curve_pts_rev.append((pt[0] - track_width, pt[1]))
# Go left from p1 by 'track_width'
p5 = (p1[0] - track_width, p1[1])
# Back to p0
top_profile = [p0, p1] + curve_pts + [p2, p3, p4] + curve_pts_rev + [p5, p0]

# Build the wire
sk = wp.moveTo(*p0)
sk = sk.lineTo(*p1)
sk = sk.spline(curve_pts)
sk = sk.lineTo(*p2)
sk = sk.lineTo(*p3)
sk = sk.lineTo(*p4)
sk = sk.spline(curve_pts_rev)
sk = sk.lineTo(*p5)
sk = sk.close()

# Extrude the L profile
result = sk.extrude(extrude_depth)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
