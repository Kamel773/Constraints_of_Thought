import cadquery as cq
import math

large_diam = 0.485133
small_diam = 0.157385
total_length = 0.993343
width = 0.243343

r1 = large_diam / 2
r2 = small_diam / 2
center_dist = total_length - (r1 + r2)

c1 = (0, 0)
c2 = (center_dist, 0)

# Angle for external tangents
angle = math.acos((r1 - r2)/center_dist)

# Tangent points
p1a = (c1[0] + r1*math.cos(angle), c1[1] + r1*math.sin(angle))
p1b = (c1[0] + r1*math.cos(-angle), c1[1] + r1*math.sin(-angle))
p2a = (c2[0] + r2*math.cos(angle), c2[1] + r2*math.sin(angle))
p2b = (c2[0] + r2*math.cos(-angle), c2[1] + r2*math.sin(-angle))

def atan2d(y, x):
    return math.degrees(math.atan2(y, x))

theta1a = atan2d(p1a[1] - c1[1], p1a[0] - c1[0])
theta1b = atan2d(p1b[1] - c1[1], p1b[0] - c1[0])
theta2a = atan2d(p2a[1] - c2[1], p2a[0] - c2[0])
theta2b = atan2d(p2b[1] - c2[1], p2b[0] - c2[0])

# Build the outline correctly as a wire (using threePointArc when appropriate)
w = (
    cq.Workplane('XY')
    .moveTo(*p1a)
    .threePointArc(c1, p1b)
    .lineTo(*p2b)
    .threePointArc(c2, p2a)
    .lineTo(*p1a)
    .close()
)

result = w.extrude(width)
result.val().exportStl('CoV.stl')