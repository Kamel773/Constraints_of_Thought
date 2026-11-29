import cadquery as cq
import math

# Triangle parameters
base = 1.5
height = 0.73113
thickness = 0.00472

# Define obtuse scalene triangle vertices
# Place base horizontally, centered at origin, one angle (obtuse) pointing up
# Vertices: A (-base/2, 0), B (base/2, 0), C (x3, height)

# To make it scalene and obtuse, offset the top vertex (C) from center
# Let's shift C by 0.15*base to the right (arbitrary asymmetry for scalene)
shift = 0.15 * base
A = (-base/2, 0)
B = (base/2, 0)
C = (shift, height)

# Create the closed triangle profile
triangle = cq.Workplane("XY").polyline([A, B, C]).close()

# Extrude symmetrically
result = triangle.extrude(thickness, both=True)

# Export
result.val().exportStl("MCTS_with_Const.stl")