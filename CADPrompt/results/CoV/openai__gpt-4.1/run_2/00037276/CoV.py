import cadquery as cq
import math

large_d = 0.485133
small_d = 0.157385
width = 0.243343
total_length = 0.993343

R1 = large_d / 2
R2 = small_d / 2
center_dist = total_length - (R1 + R2)

c1 = (0, 0)
c2 = (center_dist, 0)

# External tangent angle
# Ensure (R1 - R2)/center_dist is in valid range for acos
cos_val = (R1 - R2) / center_dist
cos_val = min(1.0, max(-1.0, cos_val))
theta = math.acos(cos_val)

# Points on large circle
tp1 = (c1[0] + R1 * math.cos(theta), c1[1] + R1 * math.sin(theta))
tp2 = (c1[0] + R1 * math.cos(-theta), c1[1] + R1 * math.sin(-theta))
# Points on small circle
tp3 = (c2[0] + R2 * math.cos(theta), c2[1] + R2 * math.sin(theta))
tp4 = (c2[0] + R2 * math.cos(-theta), c2[1] + R2 * math.sin(-theta))

result = (
    cq.Workplane('XY')
    .moveTo(tp1[0], tp1[1])
    .threePointArc((c1[0] + R1 * math.cos(math.pi), c1[1] + R1 * math.sin(math.pi)), (tp2[0], tp2[1]))
    .lineTo(tp4[0], tp4[1])
    .threePointArc((c2[0] + R2 * math.cos(math.pi), c2[1] + R2 * math.sin(math.pi)), (tp3[0], tp3[1]))
    .lineTo(tp1[0], tp1[1])
    .close()
    .extrude(width)
)

# Save the output
result.val().exportStl('CoV.stl')