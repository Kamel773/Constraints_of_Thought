import cadquery as cq
import math
# The following code meets the original request:
# - The triangle is isosceles with base 0.150756 and height 1.5
# - The two base angles are close to 90 deg
# Assign result to the final solid and export STL only

def triangle_vertices(base, height):
    # For an isosceles triangle with base b and height h, apex at (0, h), base at y=0
    # Base at (-b/2, 0), (b/2, 0). Apex at (0, h)
    return [(-base/2, 0), (base/2, 0), (0, height)]

base = 0.150756
height = 1.5
extrude_height = 0.188445

triangle_pts = triangle_vertices(base, height)
# Create 2D triangle
tri = cq.Workplane("XY").polyline(triangle_pts).close()
# Extrude to required thickness
result = tri.extrude(extrude_height)
# Export to STL
result.val().exportStl("MCTS_with_Const.stl")
