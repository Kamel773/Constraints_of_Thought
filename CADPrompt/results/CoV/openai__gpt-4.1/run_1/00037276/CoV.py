import cadquery as cq
import math

D1 = 0.485133
D2 = 0.157385
L = 0.993343
width = 0.243343

R1 = D1 / 2
R2 = D2 / 2
c1 = (0, 0)
c2 = (L, 0)
d = L

# External tangent calculation
if d <= abs(R1 - R2):
    raise ValueError('Circles overlap or are nested.')

# Angles for tangents
theta = math.acos((R1 - R2) / d)
phi = math.atan2(c2[1] - c1[1], c2[0] - c1[0])

# Tangent 1 (upper)
p1 = (c1[0] + R1 * math.cos(phi + theta), c1[1] + R1 * math.sin(phi + theta))
p2 = (c2[0] + R2 * math.cos(phi + theta), c2[1] + R2 * math.sin(phi + theta))
# Tangent 2 (lower)
p3 = (c2[0] + R2 * math.cos(phi - theta), c2[1] + R2 * math.sin(phi - theta))
p4 = (c1[0] + R1 * math.cos(phi - theta), c1[1] + R1 * math.sin(phi - theta))

# Helper for arc points
def arc_points(center, r, a1, a2, n=24):
    # Ensure CCW or CW by order of a1, a2
    # POLYLINE requires no repeating start/end point, so leave out start
    points = []
    # Handle cases where a2 < a1 (span through 0)
    delta = a2 - a1
    if delta <= 0:
        delta += 2 * math.pi
    da = delta / (n)
    for i in range(1, n):  # exclude the first point
        angle = a1 + da * i
        points.append((center[0] + r * math.cos(angle), center[1] + r * math.sin(angle)))
    return points

# Angles for arcs
a_p1 = math.atan2(p1[1] - c1[1], p1[0] - c1[0])
a_p4 = math.atan2(p4[1] - c1[1], p4[0] - c1[0])
a_p2 = math.atan2(p2[1] - c2[1], p2[0] - c2[0])
a_p3 = math.atan2(p3[1] - c2[1], p3[0] - c2[0])

# Large circle arc from p1 to p4 (CCW)
arc1 = arc_points(c1, R1, a_p1, a_p4)
# Small circle arc from p3 to p2 (CCW)
arc2 = arc_points(c2, R2, a_p3, a_p2)

# Profile assembly -- must be a valid 2D wire (no repeated points except start/end)
# Order: p1 -> arc1 (p1 NOT included, p4 last) -> p4 -> p3 -> arc2 (p3 NOT included, p2 last) -> p2
poly = [p1] + arc1 + [p4, p3] + arc2 + [p2]

# Ensure all points are tuples of float (no extra nesting)
poly = [(float(x), float(y)) for x, y in poly]

# Remove any consecutive duplicate points (which cause BRep errors)
poly_fixed = [poly[0]]
for pt in poly[1:]:
    if (abs(pt[0] - poly_fixed[-1][0]) > 1e-7 or abs(pt[1] - poly_fixed[-1][1]) > 1e-7):
        poly_fixed.append(pt)

# Minimum of 3 unique points needed for a face
if len(poly_fixed) < 3:
    raise ValueError('Not enough unique points for a valid profile.')

result = cq.Workplane('XY').polyline(poly_fixed).close().extrude(width)

# Export STL
result.val().exportStl('CoV.stl')