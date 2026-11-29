import cadquery as cq
import math

# Parameters
d_large = 0.485133
r_large = d_large / 2.0
d_small = 0.157385
r_small = d_small / 2.0
extrude_width = 0.243343
# Given total length, but instructions are to use center-to-center distance ~ d_large
center_distance = d_large

# Positioning: Place large circle at (0,0), small at (center_distance,0)
large_center = (0, 0)
small_center = (center_distance, 0)

# Calculate external tangent points
# For external tangents between two circles centered at (x1, y1) and (x2, y2) with radii r1, r2:
# The tangent lines will have the same angle from the line joining centers, given by:
# theta = atan2(y2-y1, x2-x1)
# alpha = asin((r1 - r2) / center_distance)
# For this arrangement (horizontal), y2-y1 = 0, x2-x1 = center_distance

dx = small_center[0] - large_center[0]
dy = small_center[1] - large_center[1]
d = math.hypot(dx, dy)
theta = math.atan2(dy, dx)
# For external tangent:
alpha = math.acos((r_large - r_small) / d)

# There are two tangent lines, above and below the horizontal

def get_tangent_points(c1, r1, c2, r2, above=True):
    # theta is angle from c1 to c2
    dx = c2[0] - c1[0]
    dy = c2[1] - c1[1]
    d = math.hypot(dx, dy)
    theta = math.atan2(dy, dx)
    # alpha is the angle between center line and tangent
    alpha = math.acos((r1 - r2) / d)
    if not above:
        alpha = -alpha
    # On circle 1
    angle1 = theta + alpha
    x1 = c1[0] + r1 * math.sin(angle1)
    y1 = c1[1] - r1 * math.cos(angle1)
    # On circle 2
    angle2 = theta + alpha
    x2 = c2[0] + r2 * math.sin(angle1)
    y2 = c2[1] - r2 * math.cos(angle1)
    return (x1, y1), (x2, y2)

# Get the tangent points (top and bottom)
large_tan_top, small_tan_top = get_tangent_points(large_center, r_large, small_center, r_small, above=True)
large_tan_bot, small_tan_bot = get_tangent_points(large_center, r_large, small_center, r_small, above=False)

# Build the profile
result = (
    cq.Workplane("XY")
    # Move to top tangent point on large circle
    .moveTo(*large_tan_top)
    # Draw arc (large circle) from top to bottom tangent
    .threePointArc((large_center[0] + r_large, large_center[1]), large_tan_bot)
    # Draw line to bottom tangent on small circle
    .lineTo(*small_tan_bot)
    # Draw arc (small circle) from bottom to top tangent
    .threePointArc((small_center[0] + r_small, small_center[1]), small_tan_top)
    # Draw line back to top tangent on large circle
    .lineTo(*large_tan_top)
    .close()
    .extrude(extrude_width)
)

# Export as STL
result.val().exportStl("MCTS.stl")