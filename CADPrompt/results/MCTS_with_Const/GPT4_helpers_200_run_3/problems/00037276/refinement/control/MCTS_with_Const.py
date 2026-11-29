import cadquery as cq
import math
# Parameters
d_large = 0.485133
d_small = 0.157385
extrude_w = 0.243343
total_length = 0.993343
# Radii
r1 = d_large / 2
r2 = d_small / 2
# Center separation: total_length - (r1 + r2) per request
center_dist = total_length - (r1 + r2)
# Centers
c1 = (0, 0)
c2 = (center_dist, 0)
# External tangent construction
# The angle for external tangents
# Safe for r1 > r2 and center_dist > (r1 - r2)
d = center_dist
if d <= abs(r1 - r2):
    raise ValueError("Invalid circle separation: circles overlap or are nested.")
alpha = math.acos((r1 - r2) / d)
# External tangents: both above and below the centerline
# Direction from c1 to c2 is along x axis
# Tangent points on large circle
x1_t1 = r1 * math.sin(alpha)
y1_t1 = -r1 * math.cos(alpha)
x1_t2 = -r1 * math.sin(alpha)
y1_t2 = -r1 * math.cos(alpha)
# Tangent points on small circle (relative to c2)
x2_t1 = center_dist + r2 * math.sin(alpha)
y2_t1 = -r2 * math.cos(alpha)
x2_t2 = center_dist - r2 * math.sin(alpha)
y2_t2 = -r2 * math.cos(alpha)
# Build the closed shape:
# 1. Start at tangent point on large circle (right side, below axis)
# 2. Arc along large circle from lower right tangent to lower left tangent (counterclockwise)
# 3. Tangent line from left tangent on large to left tangent on small
# 4. Arc along small circle from left tangent to right tangent (counterclockwise)
# 5. Tangent line from right tangent on small to right tangent on large (closing loop)
wp = cq.Workplane("XY")
profile = (
    wp.moveTo(x1_t1, y1_t1)
    # Arc along large circle, counterclockwise, from right tangent to left tangent
    .radiusArc((x1_t2, y1_t2), r1)
    # Tangent line to small circle's left tangent
    .lineTo(x2_t2, y2_t2)
    # Arc along small circle, counterclockwise, from left tangent to right tangent
    .radiusArc((x2_t1, y2_t1), r2)
    # Tangent line back to starting point
    .lineTo(x1_t1, y1_t1)
    .close()
)
# Extrude
result = profile.extrude(extrude_w)
result.val().exportStl("MCTS_with_Const.stl")
