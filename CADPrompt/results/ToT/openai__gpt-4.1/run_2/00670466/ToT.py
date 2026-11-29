import cadquery as cq
import math

# Triangle parameters
base = 0.150756
height = 1.5
extrude_height = 0.188445

# The two base angles are close to 90 degrees,
# so the triangle is very tall and narrow.
# Place the base symmetrically around the Y axis.

# Coordinates of base vertices
p1 = (-base/2, 0)
p2 = (base/2, 0)
# Top vertex
p3 = (0, height)

# Create the triangular face
triangle = (
    cq.Workplane("XY")
    .polyline([p1, p2, p3, p1])
    .close()
    .extrude(extrude_height)
)

# Export to STL
triangle.val().exportStl("ToT.stl")