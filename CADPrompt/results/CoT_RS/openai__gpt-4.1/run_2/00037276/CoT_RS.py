import cadquery as cq
import math

# Dimensions from the description
D1 = 0.485133  # Large circle diameter
D2 = 0.157385  # Small circle diameter
L_total = 0.993343  # Total center-to-center length
extrude_width = 0.243343

R1 = D1 / 2
R2 = D2 / 2

# The distance between circle centers is:
d = L_total - (R1 + R2)

# Place large circle at origin, small circle along X
offset = R1 + d + R2

# Vector from big to small circle:
A = cq.Vector(0, 0)
B = cq.Vector(offset, 0)

dist = offset
r = R1
R = R2

# For radiusArc to work, arc radius must be >= (chord length)/2
# We'll connect tangent points with lines instead of arcs to avoid math domain errors

# Angle for tangent points
if dist <= abs(r - R):
    raise ValueError("Circles are contained or overlapping; cannot compute external tangents.")
alpha = math.acos((r - R) / dist)

# Points on large circle
y1 = r * math.cos(alpha)
x1 = r * math.sin(alpha)
P1 = cq.Vector(x1, y1)
P2 = cq.Vector(-x1, y1)

# Points on small circle
Q1 = B + cq.Vector(-R * math.sin(alpha), R * math.cos(alpha))
Q2 = B + cq.Vector(R * math.sin(alpha), R * math.cos(alpha))

# Build the closed profile: P1 -> Q1 -> Q2 -> P2 -> P1
result = (
    cq.Workplane("XY")
      .moveTo(P1.x, P1.y)
      .lineTo(Q1.x, Q1.y)
      .lineTo(Q2.x, Q2.y)
      .lineTo(P2.x, P2.y)
      .close()
      .extrude(extrude_width)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
