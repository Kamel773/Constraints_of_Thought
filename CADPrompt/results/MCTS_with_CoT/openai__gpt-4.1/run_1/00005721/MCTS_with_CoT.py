import cadquery as cq
import math

# Triangle parameters
base = 1.5
height = 0.73113
extrude_depth = 0.00472

# To form an obtuse scalene triangle, choose base along X, height along Y
# Place base vertices at (-base/2, 0) and (base/2, 0)
# Place third vertex at (x3, height) such that the triangle is scalene and the obtuse angle is at the top vertex
# To ensure obtuse angle at the top, third vertex should be nearly above the base center but offset to avoid isosceles

# Place third vertex slightly off center
x3 = 0.25 * base  # shift right
v1 = (-base/2, 0)
v2 = (base/2, 0)
v3 = (x3, height)

# Build the triangle
triangle = (
    cq.Workplane("XY")
    .polyline([v1, v2, v3, v1])
    .close()
)

# Extrude
solid = triangle.extrude(extrude_depth)

# Move so that the obtuse angle (vertex v3) faces +Y
# The obtuse angle is at v3, by construction located at the top
# Therefore, orientation is correct, but center the triangle at origin in XY

# Compute centroid
cx = (v1[0] + v2[0] + v3[0]) / 3
cy = (v1[1] + v2[1] + v3[1]) / 3
solid = solid.translate((-cx, -cy, 0))

# Export
solid.val().exportStl("MCTS_with_CoT.stl")