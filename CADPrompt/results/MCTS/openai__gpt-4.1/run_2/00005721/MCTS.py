import cadquery as cq
from math import sqrt

# Parameters
total_base = 1.5        # base length
height = 0.73113        # vertical height
extrude_depth = 0.00472 # extrusion depth

# For an obtuse scalene triangle, let's choose the following:
# - Base from (-base/2, 0) to (base/2, 0)
# - Third point above base, offset to one side to make it scalene and obtuse
# Place the obtuse angle at the top

# Let's choose the top vertex to be offset horizontally from center so that the triangle is scalene and obtuse
# Place the obtuse angle at the top vertex

# Let bottom vertices:
A = (-total_base/2, 0)
B = ( total_base/2, 0)

# Place C above base, offset far enough to create an obtuse angle at C
# For example, shift C quite far to the left (x_shift < 0)
# Choose the x offset such that the triangle is scalene and the top angle is obtuse
x_shift = -0.4 * total_base   # shift left
C = (x_shift, height)

# Calculate centroid
centroid_x = (A[0] + B[0] + C[0]) / 3
centroid_y = (A[1] + B[1] + C[1]) / 3

# Shift all points so that centroid is at (0,0)
A_c = (A[0] - centroid_x, A[1] - centroid_y)
B_c = (B[0] - centroid_x, B[1] - centroid_y)
C_c = (C[0] - centroid_x, C[1] - centroid_y)

# Build the triangle sketch
t = (
    cq.Workplane("XY")
      .polyline([A_c, B_c, C_c, A_c])
      .close()
      .extrude(extrude_depth)
)

# Export as STL
t.val().exportStl("MCTS.stl")