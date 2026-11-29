import cadquery as cq
from math import sqrt, pi, cos, sin

# Triangle parameters
side = 0.929516
triangle_height = sqrt(3) / 2 * side

diam = 2/3 * side  # 0.619677
radius = diam / 2

# Triangle vertices (pointing downwards)
# Place base parallel to X axis, and point downwards (apex at bottom)
# p0: bottom apex at (0, 0)
p0 = (0, 0)
# p1 and p2: upper left and upper right
p1 = (-side/2, triangle_height)
p2 = (side/2, triangle_height)

# For the semicircular cutout at the bottom apex:
# Center at p0, semicircle from p1 side to p2 side, cuts upwards
# The arc starts at left, goes up and right (semicircle centered at (0,0), from theta=pi to theta=0)
num_arc_points = 64
arc_pts = []
for i in range(num_arc_points + 1):
    theta = pi - (i / num_arc_points) * pi
    x = p0[0] + radius * cos(theta)
    y = p0[1] + radius * sin(theta)
    arc_pts.append((x, y))

# Build the profile: start at p1, go to p2, then to p0 (apex), then around the semicircle (counterclockwise), then back to p1
profile_pts = [p1, p2, p0]
profile_pts.extend(arc_pts)
profile_pts.append(p1)

# Make the wire and extrude
result = cq.Workplane("XY").polyline(profile_pts).close().extrude(0.3)
result.val().exportStl("MCTS_with_Const.stl")
