import cadquery as cq
import math

# Parameters
base = 0.150756
height = 1.5
extrude_height = 0.188445

# Calculate triangle vertices
# Place base along X axis, centered
x1 = -base/2
y1 = 0
x2 = base/2
y2 = 0
# Apex at (0, height)
x3 = 0
y3 = height

# Create 2D triangle
triangle = (
    cq.Workplane("XY")
    .polyline([(x1, y1), (x2, y2), (x3, y3), (x1, y1)])
    .close()
)

# Extrude to make a 3D solid
result = triangle.extrude(extrude_height)

# Export the result as STL
result.val().exportStl("MCTS_with_Const.stl")
