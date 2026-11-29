import cadquery as cq
import math

# Parameters
total_base = 1.5
height = 0.73113
depth = 0.00472

# To create a scalene obtuse triangle, define three points:
# Place base vertices at (-base/2, 0) and (base/2, 0)
# Place the third vertex at (x3, h), such that the triangle is obtuse and scalene.
# Let's choose the obtuse angle at the left vertex (-base/2, 0)
# To ensure a scalene obtuse triangle, the third vertex should not be at the midpoint.
# Let's set the third vertex right of center (e.g., x3 = 0.8*base/2)
x1, y1 = -total_base/2, 0
x2, y2 = total_base/2, 0
x3, y3 = 0.3 * total_base/2, height  # x3 off-center for scalene, obtuse angle at (x1, y1)

# Triangle vertices
pts = [
    (x1, y1),
    (x2, y2),
    (x3, y3)
]

# Sketch the triangle centered on the XY plane
triangle = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
    .extrude(depth)
)

# Find the obtuse angle vertex (should be at (x1, y1))
# To point the obtuse angle upward, rotate so that vector from (x1, y1) to (x3, y3) points along +Y
# Current direction from (x1, y1) to (x3, y3):
dx = x3 - x1
# dy = y3 - y1
angle = math.atan2(y3 - y1, x3 - x1)  # angle from (x1, y1) to (x3, y3)
# We want this edge to point along +Y (90 deg), so rotate by (90 deg - angle) about Z
rotate_deg = math.degrees(math.pi/2 - angle)

triangle = triangle.rotate((0,0,0), (0,0,1), rotate_deg)

# Export as STL
triangle.val().exportStl("MCTS.stl")