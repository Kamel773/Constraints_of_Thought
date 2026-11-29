import cadquery as cq
from math import sin, cos, pi

# Step 1: Define the starting point of the L sketch at the origin
start_point = (0, 0)

# Step 2: Draw the horizontal section of the L
dx = 0.024896  # horizontal length
point1 = (dx, 0)

# Step 3: Create a slightly curved vertical section using a spline
# We'll approximate the spline with 2 control points to form a gentle curve upward
# The spline starts at point1, curves upward (y+ direction)
# Let's curve to the left a tiny bit for slight curvature
spline_length = 0.752339
# We'll define two intermediate spline control points
# Control point 1: gentle left and up
cp1 = (dx - 0.01, spline_length * 0.4)
# Control point 2: nearly vertical, almost at full length
cp2 = (dx - 0.005, spline_length * 0.8)
# Spline end point
point2 = (dx, spline_length)  # back to x=dx at the top

# Step 4: Continue the vertical section with a straight line upward
dy2 = 0.08  # arbitrary short vertical extension after the spline
y3 = spline_length + dy2
point3 = (dx, y3)

# Step 5: Complete the L profile by connecting back to the origin, closing the sketch
# We'll trace: start_point -> point1 (horizontal) -> spline (to point2) -> point3 (vertical) -> back to start_point

# Create the 2D sketch
result = (
    cq.Workplane("XY")
    .moveTo(*start_point)
    .lineTo(*point1)
    .spline([cp1, cp2, point2])
    .lineTo(*point3)
    .lineTo(*start_point)
    .close()
)

# Step 6: Extrude the closed sketch to the specified depth
depth = 0.018672
solid = result.extrude(depth)

# Export to STL
solid.val().exportStl("Const.stl")