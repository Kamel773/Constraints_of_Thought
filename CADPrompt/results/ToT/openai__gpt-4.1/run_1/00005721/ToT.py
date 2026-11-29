import cadquery as cq
import math

# Triangle parameters
length = 1.5         # base length
width = 0.73113      # height (vertical distance from base to top vertex)
depth = 0.00472      # extrusion depth

# Define vertices for an obtuse scalene triangle
# Place base along X axis, centered at origin
# A (left base): (-length/2, 0)
# B (right base): (length/2, 0)
# C (top, shifted to make obtuse and scalene):
# Let's place C above the base, but NOT at the midpoint, and offset in X to make it scalene and obtuse

offset_x = 0.3  # Offset to the right from center, so triangle is scalene and obtuse

ptA = (-length/2, 0)
ptB = (length/2, 0)
ptC = (offset_x, width)

# Center the triangle in the XY plane
# Calculate centroid
cx = (ptA[0] + ptB[0] + ptC[0]) / 3
cy = (ptA[1] + ptB[1] + ptC[1]) / 3

# Shift points so centroid is at (0,0)
ptA_c = (ptA[0] - cx, ptA[1] - cy)
ptB_c = (ptB[0] - cx, ptB[1] - cy)
ptC_c = (ptC[0] - cx, ptC[1] - cy)

# Create the 2D triangle
tri = cq.Workplane('XY').polyline([ptA_c, ptB_c, ptC_c, ptA_c]).close()
# Extrude the triangle
model = tri.extrude(depth)

# Export to STL
model.val().exportStl("ToT.stl")