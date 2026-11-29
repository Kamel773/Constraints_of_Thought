import cadquery as cq
import math
# Triangle parameters
base = 0.150756
height = 1.5
# The triangle is isosceles with base angles close to 90 deg.
# To get base angles close to 90 deg, the triangle must be very tall and narrow.
# Place the base centered at the origin for symmetry.
# Base vertices:
x1 = -base/2
x2 = base/2
y_base = 0
# Apex:
x3 = 0
y3 = height
# Define the triangle points
triangle_pts = [
    (x1, y_base),
    (x2, y_base),
    (x3, y3)
]
# Create the 2D triangle
tri = cq.Workplane("XY").polyline(triangle_pts).close()
# Extrude to required thickness
result = tri.extrude(0.188445)
# Export to STL
result.val().exportStl("MCTS_with_Const.stl")