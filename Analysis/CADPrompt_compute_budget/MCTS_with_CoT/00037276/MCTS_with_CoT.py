import cadquery as cq
import math

# Parameters
large_diam = 0.485133
small_diam = 0.157385
extrude_width = 0.243343
total_length = 0.993343
large_r = large_diam / 2
small_r = small_diam / 2
# Center-to-center distance between circles
center_dist = total_length - (large_r + small_r)

# Place large circle at origin, small circle at (center_dist, 0)
large_center = (0, 0)
small_center = (center_dist, 0)

# Compute tangent points
# The external tangents between two circles
# Alpha is the angle to the tangent points from the center line
# For external tangents:
d = center_dist
r1 = large_r
r2 = small_r
if d <= abs(r1 - r2):
    raise ValueError("Circles are overlapping or concentric; tangents undefined.")
# The angle from the line joining centers to the external tangent
alpha = math.acos((r1 - r2) / d)

# Direction from large to small center
theta = math.atan2(small_center[1] - large_center[1], small_center[0] - large_center[0])

# External tangent points (upper and lower)
# For both circles, the tangent points are offset by +alpha and -alpha from center line
# Upper tangent
angle1 = theta + alpha
angle2 = theta + alpha
pt1 = (large_center[0] + r1 * math.cos(angle1), large_center[1] + r1 * math.sin(angle1))
pt2 = (small_center[0] + r2 * math.cos(angle2), small_center[1] + r2 * math.sin(angle2))
# Lower tangent
angle3 = theta - alpha
angle4 = theta - alpha
pt3 = (small_center[0] + r2 * math.cos(angle4), small_center[1] + r2 * math.sin(angle4))
pt4 = (large_center[0] + r1 * math.cos(angle3), large_center[1] + r1 * math.sin(angle3))

# Build the profile
result = (
    cq.Workplane("XY")
    .moveTo(*pt1)
    .threePointArc(large_center, pt4)
    .lineTo(*pt3)
    .threePointArc(small_center, pt2)
    .lineTo(*pt1)
    .close()
    .extrude(extrude_width)
)

result.val().exportStl("MCTS_with_CoT.stl")