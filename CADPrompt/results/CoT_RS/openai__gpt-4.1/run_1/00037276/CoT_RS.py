import cadquery as cq
import math

# Dimensions
D1 = 0.485133  # Large circle diameter
D2 = 0.157385  # Small circle diameter
L_total = 0.993343  # Total length (center to center + radii)
extrude_width = 0.243343

R1 = D1 / 2
R2 = D2 / 2

# The separation between centers is:
# The description says: 'separated by a distance ~ diameter of the larger circle, which is calculated as the difference between the total length and the sum of the radii of the two circles.'
# So:
sep = L_total - (R1 + R2)

# Place large circle at (0, 0), small circle at (sep, 0)
center1 = (0, 0)
center2 = (sep, 0)

# Find the tangent points between the two circles (external tangents)
# For external tangents, the direction vector between centers is (sep, 0)
# The tangents will be above and below the line
# Angle offset from the horizontal is theta, where:
# sin(theta) = (R1 - R2) / sep
# So:
dy = R1 - R2
sin_theta = dy / sep
if abs(sin_theta) > 1:
    raise ValueError("Invalid geometry: circles are too close or overlapping.")
theta = math.asin(sin_theta)

# The tangent points on circle 1 (large) and circle 2 (small)
def get_tangent_points(center1, r1, center2, r2):
    dx = center2[0] - center1[0]
    dy = center2[1] - center1[1]
    d = math.hypot(dx, dy)
    # External tangents
    # angle between centers
    angle = math.atan2(dy, dx)
    # angle offset
    offset = math.acos((r1 - r2) / d)
    # First tangent (top)
    theta1 = angle + offset
    # Second tangent (bottom)
    theta2 = angle - offset

    # Tangent points on large circle
    pt1a = (center1[0] + r1 * math.cos(theta1), center1[1] + r1 * math.sin(theta1))
    pt1b = (center1[0] + r1 * math.cos(theta2), center1[1] + r1 * math.sin(theta2))
    # Tangent points on small circle
    pt2a = (center2[0] + r2 * math.cos(theta1), center2[1] + r2 * math.sin(theta1))
    pt2b = (center2[0] + r2 * math.cos(theta2), center2[1] + r2 * math.sin(theta2))

    return (pt1a, pt2a, pt1b, pt2b)

pt1a, pt2a, pt1b, pt2b = get_tangent_points(center1, R1, center2, R2)

# Now draw the profile: start at pt1a (top tangent on large), arc to pt1b (bottom tangent on large),
# line to pt2b (bottom tangent on small), arc to pt2a (top tangent on small), line back to pt1a

# Make the profile
profile = (
    cq.Workplane("XY")
    .moveTo(*pt1a)
    .threePointArc(center1, pt1b)
    .lineTo(*pt2b)
    .threePointArc(center2, pt2a)
    .lineTo(*pt1a)
    .close()
)

# Extrude
result = profile.extrude(extrude_width)

# Export
result.val().exportStl("CoT_RS.stl")