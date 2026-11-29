import cadquery as cq
import math

# Triangle parameters
base = 0.150756
height = 1.5
extrude_height = 0.188445

# Since the base angles are close to 90 degrees, the triangle is very tall and narrow.
# Let's place the base centered at (0,0) for symmetry.

# Base endpoints
x1, y1 = -base/2, 0
x2, y2 = base/2, 0
# Top vertex above the midpoint of the base
x3, y3 = 0, height

triangle_pts = [(x1, y1), (x2, y2), (x3, y3)]

result = (
    cq.Workplane("XY")
      .polyline(triangle_pts)
      .close()
      .extrude(extrude_height)
)

result.val().exportStl("ToT.stl")