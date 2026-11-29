import cadquery as cq
import math
large_diam = 0.485133
small_diam = 0.157385
extrude_width = 0.243343
total_length = 0.993343
center_dist = 0.739837
r1 = large_diam / 2
r2 = small_diam / 2
d = center_dist
if d <= abs(r1 - r2):
    raise ValueError('Circles are overlapping or contained.')
theta = math.acos((r1 - r2) / d)
angle1 = theta
x1a = r1 * math.cos(angle1)
y1a = r1 * math.sin(angle1)
x2a = d - r2 * math.cos(angle1)
y2a = r2 * math.sin(angle1)
angle2 = -theta
x1b = r1 * math.cos(angle2)
y1b = r1 * math.sin(angle2)
x2b = d - r2 * math.cos(angle2)
y2b = r2 * math.sin(angle2)
result = (
    cq.Workplane('XY')
    .moveTo(x1a, y1a)
    .threePointArc((0, r1), (x1b, y1b))
    .lineTo(x2b, y2b)
    .threePointArc((d, r2), (x2a, y2a))
    .lineTo(x1a, y1a)
    .close()
    .extrude(extrude_width)
)
result.val().exportStl("MCTS_with_CoT.stl")