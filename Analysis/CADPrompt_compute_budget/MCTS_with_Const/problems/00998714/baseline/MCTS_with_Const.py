import cadquery as cq
import math

# Triangle parameters
side = 0.929516
height = side * math.sqrt(3) / 2  # Height of equilateral triangle

# Semicircle parameters
diam = 0.619677
radius = diam / 2

# Triangle pointing down, base at top, vertex at (0, 0):
p0 = (0, 0)
# Left and right base vertices
offset_x = side / 2
p1 = (-offset_x, height)
p2 = (offset_x, height)

# Start sketch
wp = cq.Workplane("XY")

# Draw triangle
triangle = wp.polyline([p0, p1, p2, p0])

# Cut semicircle from bottom vertex (p0)
# Semicircle center is at (0, 0), arc from left to right across the base
theta1 = math.pi  # 180 deg (left)
theta2 = 0        # 0 deg (right)
arc_start = (radius * math.cos(theta1), radius * math.sin(theta1))  # (-radius, 0)
arc_end = (radius * math.cos(theta2), radius * math.sin(theta2))    # (radius, 0)

# Move to start of arc, draw semicircle, then close back to base vertex
triangle = (triangle.moveTo(*arc_start)
    .threePointArc((0, -radius), arc_end)
    .close())

# Extrude to height 0.3 units
result = triangle.extrude(0.3)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
