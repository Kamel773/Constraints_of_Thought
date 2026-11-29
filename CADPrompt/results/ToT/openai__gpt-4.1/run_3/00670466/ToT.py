import cadquery as cq
import math

# Triangle parameters
base = 0.150756
height = 1.5
extrude_height = 0.188445

# The triangle is isosceles, with two base angles near 90 degrees
# Place base vertices at (-base/2, 0) and (base/2, 0)
# The third vertex is at (0, height)

pts = [
    (-base/2, 0),
    (base/2, 0),
    (0, height)
]

result = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
    .extrude(extrude_height)
)

result.val().exportStl("ToT.stl")