import cadquery as cq
import math

# Parameters
total_length = 1.5  # base length
height = 0.73113    # height from base to top vertex (width)
depth = 0.00472     # extrusion depth

# To create an obtuse scalene triangle, choose points so that one angle > 90°, and all sides are different.
# Place base horizontally, centered at (0,0), and make the obtuse angle at the top vertex.

# Let base endpoints be:
A = (-total_length/2, 0)
B = (total_length/2, 0)

# For obtuse angle at C (top), pick C such that it is above the base and not equidistant from A and B.
# Place C at (x, height). To get obtuseness and scalene:
# Let's choose x = 0.5 (not centered, so triangle is scalene)
C_x = 0.5  # shift off center
C = (C_x, height)

# Create the triangle and extrude
triangle = (
    cq.Workplane("XY")
      .polyline([A, B, C])
      .close()
      .center(0, height/2)  # Center the triangle in Y
      .extrude(depth)
)

# Export to STL
triangle.val().exportStl("CoT_RS.stl")