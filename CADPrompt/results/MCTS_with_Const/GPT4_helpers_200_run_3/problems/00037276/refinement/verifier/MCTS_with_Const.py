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
# Center distance: per request, centers are separated by (total_length - (r1 + r2))
center_dist = total_length - (r1 + r2)
# Sanity check
if center_dist <= abs(r1 - r2):
    raise ValueError("Circles overlap or are nested; invalid distance.")
# The angle for the external tangent
angle = math.acos((r1 - r2) / center_dist)
# External tangent points on large circle (center at (0,0))
x1_t1 = r1 * math.sin(angle)
y1_t1 = -r1 * math.cos(angle)
x1_t2 = -r1 * math.sin(angle)
y1_t2 = -r1 * math.cos(angle)
# External tangent points on small circle (center at (center_dist, 0))
x2_t1 = center_dist + r2 * math.sin(angle)
y2_t1 = -r2 * math.cos(angle)
x2_t2 = center_dist - r2 * math.sin(angle)
y2_t2 = -r2 * math.cos(angle)
# Create profile
wp = cq.Workplane("XY")
profile = (
    wp.moveTo(x1_t1, y1_t1)
    .threePointArc((0, -r1), (x1_t2, y1_t2))
    .lineTo(x2_t2, y2_t2)
    .threePointArc((center_dist, -r2), (x2_t1, y2_t1))
    .lineTo(x1_t1, y1_t1)
    .close()
)
# Extrude
result = profile.extrude(extrude_w)
result.val().exportStl("MCTS_with_Const.stl")
