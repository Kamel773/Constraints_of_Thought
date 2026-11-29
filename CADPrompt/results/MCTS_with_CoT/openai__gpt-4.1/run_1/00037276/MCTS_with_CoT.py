import cadquery as cq
import math

large_diameter = 0.485133
small_diameter = 0.157385
total_length = 0.993343
extrude_width = 0.243343
separation = 0.735474
r_large = large_diameter / 2
r_small = small_diameter / 2
center1 = (0, 0)
center2 = (separation, 0)
dx = center2[0] - center1[0]
dy = center2[1] - center1[1]
dist = math.hypot(dx, dy)
d = dist
r0 = r_large
r1 = r_small
# Check for valid tangent calculation
if d <= abs(r0 - r1):
    raise ValueError("No external tangents exist for given circle positions and radii.")
y = (r0 - r1) * d / (r0 + r1)
if y**2 > r0**2:
    y = math.copysign(min(abs(y), abs(r0)), y)
x_offset = math.sqrt(max(r0**2 - y**2, 0))
pt_a = (center1[0] + x_offset, center1[1] + y)
pt_d = (center1[0] + x_offset, center1[1] - y)
pt_b = (center2[0] + (x_offset * r1 / r0), center2[1] + (y * r1 / r0))
pt_c = (center2[0] + (x_offset * r1 / r0), center2[1] - (y * r1 / r0))
wp = cq.Workplane('XY')
wp = wp.moveTo(*pt_a)
wp = wp.radiusArc(pt_d, -r_large)
wp = wp.lineTo(*pt_c)
wp = wp.radiusArc(pt_b, -r_small)
wp = wp.lineTo(*pt_a)
result = wp.close().extrude(extrude_width)
result.val().exportStl("MCTS_with_CoT.stl")