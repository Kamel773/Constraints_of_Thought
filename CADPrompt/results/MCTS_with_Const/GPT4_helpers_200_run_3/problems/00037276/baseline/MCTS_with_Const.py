import cadquery as cq
import math
# Parameters
large_d = 0.485133
small_d = 0.157385
extrude_w = 0.243343
total_length = 0.993343
# Radii
r1 = large_d / 2
r2 = small_d / 2
# Center distance: as per description, centers are separated by total_length - (r1 + r2)
center_dist = total_length - (r1 + r2)
# Place large circle at (0,0), small at (center_dist, 0)
# Compute the tangent points
# The two external tangents between the circles
# The angle for the tangent is:
d = center_dist
if d <= abs(r1 - r2):
    raise ValueError("Circles overlap or are nested; invalid distance.")
angle = math.acos((r1 - r2) / d)
# Unit vector from large to small
ux, uy = 1, 0
# External tangent points on large circle:
theta = angle
x1_t1 = r1 * math.sin(theta)
y1_t1 = -r1 * math.cos(theta)
x1_t2 = -r1 * math.sin(theta)
y1_t2 = -r1 * math.cos(theta)
# External tangent points on small circle (relative to small center):
x2_t1 = center_dist + r2 * math.sin(theta)
y2_t1 = -r2 * math.cos(theta)
x2_t2 = center_dist - r2 * math.sin(theta)
y2_t2 = -r2 * math.cos(theta)
# Start sketching
wp = cq.Workplane("XY")
# Move to first tangent point on large circle
profile = (
    wp.moveTo(x1_t1, y1_t1)
    # Arc on large circle from t1 to t2
    .threePointArc((0, r1), (x1_t2, y1_t2))
    .threePointArc((0, -r1), (x1_t1, y1_t1))
    # Tangent line to small circle
    .lineTo(x2_t1, y2_t1)
    # Arc on small circle from t1 to t2
    .threePointArc((center_dist, r2), (x2_t2, y2_t2))
    .threePointArc((center_dist, -r2), (x2_t1, y2_t1))
    # Tangent back to large
    .close()
)
# Extrude
result = profile.extrude(extrude_w)
result.val().exportStl("MCTS_with_Const.stl")