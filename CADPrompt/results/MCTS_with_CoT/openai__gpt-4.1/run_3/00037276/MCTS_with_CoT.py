import cadquery as cq
import math

# Dimensions
large_diam = 0.485133
small_diam = 0.157385
extrude_width = 0.243343
center_sep = 0.728558

# Radii
large_rad = large_diam / 2
small_rad = small_diam / 2

# Circle centers
c1 = (0, 0)
c2 = (center_sep, 0)

# Vector from c1 to c2
dx = c2[0] - c1[0]
dy = c2[1] - c1[1]
d = math.hypot(dx, dy)

# Angle between centers
angle = math.atan2(dy, dx)

# Calculate angle offset for tangent points
# The two external tangents are symmetric about the line connecting centers
# Let r1 = large_rad, r2 = small_rad, d = center_sep
r1 = large_rad
r2 = small_rad
assert d > abs(r1 - r2)
alpha = math.acos((r1 - r2) / d)  # angle from center-center line to tangent point

# First tangent (upper)
theta1 = angle + alpha
theta2 = angle + alpha
# Second tangent (lower)
theta3 = angle - alpha
theta4 = angle - alpha

# Tangent points on large circle
pt1 = (c1[0] + r1 * math.cos(theta1), c1[1] + r1 * math.sin(theta1))
pt3 = (c1[0] + r1 * math.cos(theta3), c1[1] + r1 * math.sin(theta3))
# Tangent points on small circle
pt2 = (c2[0] + r2 * math.cos(theta2), c2[1] + r2 * math.sin(theta2))
pt4 = (c2[0] + r2 * math.cos(theta4), c2[1] + r2 * math.sin(theta4))

# Start sketch
wp = cq.Workplane("XY")
# Draw large arc from pt1 to pt3
wp = wp.moveTo(pt1[0], pt1[1])
wp = wp.radiusArc((pt3[0], pt3[1]), -r1)  # negative for correct arc direction
# Draw lower tangent line from pt3 to pt4
wp = wp.lineTo(pt4[0], pt4[1])
# Draw small arc from pt4 to pt2
wp = wp.radiusArc((pt2[0], pt2[1]), -r2)
# Draw upper tangent line from pt2 to pt1
wp = wp.lineTo(pt1[0], pt1[1])
# Close profile automatically

# Extrude
result = wp.close().extrude(extrude_width)

# Export
result.val().exportStl("MCTS_with_CoT.stl")