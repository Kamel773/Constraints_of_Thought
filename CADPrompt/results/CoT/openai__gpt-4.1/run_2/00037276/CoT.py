import cadquery as cq
import math

# Parameters
d_large = 0.485133  # Diameter of large circle
r_large = d_large / 2

d_small = 0.157385  # Diameter of small circle
r_small = d_small / 2

total_length = 0.993343
extrude_width = 0.243343

# Distance between centers: (total_length - sum of radii)
d_center = total_length - (r_large + r_small)

# Center positions
center1 = (0, 0)
center2 = (d_center, 0)

# Calculate external tangents
# Angle between centers
angle = math.atan2(center2[1] - center1[1], center2[0] - center1[0])

# External tangent angle offset
# https://math.stackexchange.com/questions/2248617/finding-the-points-of-tangency-on-two-circles

r_diff = r_large - r_small
l = math.hypot(center2[0] - center1[0], center2[1] - center1[1])
alpha = math.acos(r_diff / l)

# Points of tangency on first tangent
# First tangent (upper)
theta1 = angle + alpha

# Tangency points on large circle
x1_tan1 = center1[0] + r_large * math.cos(theta1)
y1_tan1 = center1[1] + r_large * math.sin(theta1)

# Tangency points on small circle
x2_tan1 = center2[0] + r_small * math.cos(theta1)
y2_tan1 = center2[1] + r_small * math.sin(theta1)

# Second tangent (lower)
theta2 = angle - alpha

x1_tan2 = center1[0] + r_large * math.cos(theta2)
y1_tan2 = center1[1] + r_large * math.sin(theta2)

x2_tan2 = center2[0] + r_small * math.cos(theta2)
y2_tan2 = center2[1] + r_small * math.sin(theta2)

# Now build the wire: start at upper tangency point on large circle,
# arc around large circle to lower tangency, line to lower tangency on small circle,
# arc around small circle back to upper tangency, then close with line

result = (
    cq.Workplane("XY")
    .moveTo(x1_tan1, y1_tan1)
    # Arc along large circle
    .threePointArc((center1[0] + r_large * math.cos((theta1 + theta2) / 2),
                   center1[1] + r_large * math.sin((theta1 + theta2) / 2)),
                  (x1_tan2, y1_tan2))
    # Line to small circle lower tangency
    .lineTo(x2_tan2, y2_tan2)
    # Arc along small circle
    .threePointArc((center2[0] + r_small * math.cos((theta2 + theta1) / 2),
                   center2[1] + r_small * math.sin((theta2 + theta1) / 2)),
                  (x2_tan1, y2_tan1))
    # Line back to starting point
    .lineTo(x1_tan1, y1_tan1)
    .close()
    .extrude(extrude_width)
)

# Export to STL
result.val().exportStl("CoT.stl")
