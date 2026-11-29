import cadquery as cq
import math

# Triangle parameters
base = 1.5
height = 0.73113
depth = 0.00472

# Define obtuse scalene triangle vertices
# Place base horizontally, centered at origin (X axis), and tip above base
# Let base from (-base/2, 0) to (base/2, 0)
# Place the third point at (x3, height), such that triangle is obtuse and scalene
# Choose x3 to make triangle obtuse (angle > 90 deg at base left vertex)
# Let's pick x3 = -0.35 * base (placing vertex left of center)
x3 = -0.35 * base
y3 = height

# Vertices
p1 = (-base/2, 0)        # Left base
p2 = (base/2, 0)         # Right base
p3 = (x3, y3)            # Top (obtuse angle at p1)

# Create the triangle sketch
triangle = (
    cq.Workplane("XY")
    .polyline([p1, p2, p3, p1])
    .close()
)

# Extrude
solid = triangle.extrude(depth)

# Move centroid to origin (should already be centered, but enforce)
center = solid.val().Center()
solid = solid.translate((-center.x, -center.y, -center.z))

# Export STL
solid.val().exportStl("MCTS.stl")