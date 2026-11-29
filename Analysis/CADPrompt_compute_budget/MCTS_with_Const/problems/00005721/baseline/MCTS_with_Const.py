import cadquery as cq
import math

# Triangle parameters
base = 1.5
height = 0.73113
thickness = 0.00472

# Define points for an obtuse scalene triangle
# Place base horizontally, centered at origin
# Vertices: A (left base), B (right base), C (top obtuse)
A = (-base/2, -height/2)
B = (base/2, -height/2)
# Obtain C so that triangle is scalene and obtuse at C
# Place C at (x, y) above base, not equidistant from A or B
C = (0.45, height/2)

# Create the 2D triangle profile
triangle = cq.Workplane("XY").polyline([A, B, C, A]).close()

# Extrude symmetrically
result = triangle.extrude(thickness, both=True)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")