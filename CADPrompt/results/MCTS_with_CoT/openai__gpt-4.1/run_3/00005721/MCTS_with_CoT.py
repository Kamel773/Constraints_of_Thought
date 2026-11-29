import cadquery as cq
import math

# Triangle parameters
base = 1.5
height = 0.73113
thickness = 0.00472

# Define an obtuse scalene triangle
# Let's choose the obtuse angle at the top vertex
# Place base from (-base/2, 0) to (base/2, 0)
# Set third vertex so triangle is scalene and obtuse at top
# Place point A (left base): (-base/2, 0)
# Place point B (right base): (base/2, 0)
# Place point C (top vertex): (x3, height)
# To ensure obtuse and scalene, offset top vertex from x=0

# Place top vertex 0.3 units to the right of center for scalene character
x3 = 0.3
p1 = (-base/2, 0)
p2 = (base/2, 0)
p3 = (x3, height)

# Create the triangle profile
triangle = cq.Workplane("XY").polyline([p1, p2, p3, p1]).close()

# Extrude to thickness
solid = triangle.extrude(thickness)

# Center the solid by moving its centroid to (0,0,0)
def recenter_to_origin(obj):
    center = obj.val().Center()
    return obj.translate((-center.x, -center.y, -center.z))

result = recenter_to_origin(solid)

result.val().exportStl("MCTS_with_CoT.stl")