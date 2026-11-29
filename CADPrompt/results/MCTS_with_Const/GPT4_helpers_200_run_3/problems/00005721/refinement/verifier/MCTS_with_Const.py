import cadquery as cq
import math

base = 1.5
height = 0.73113
thickness = 0.00472

# Compute vertices for a scalene, obtuse triangle, centered
# Place base at y=0 from (-base/2,0) to (base/2,0)
# Position C (top vertex) to the right for scalene and obtuse angle at C
# The obtuse angle should point upwards (at C)

# To ensure obtuse and scalene, place C well off center
# Let's try C at x = base*0.45 (so, not at center, and enough offset for obtuseness)
C_x = base * 0.45
C = (C_x, height)
A = (-base/2, 0)
B = (base/2, 0)

# Center the triangle on XY plane
# Compute centroid
centroid_x = (A[0] + B[0] + C[0]) / 3
centroid_y = (A[1] + B[1] + C[1]) / 3

A_c = (A[0] - centroid_x, A[1] - centroid_y)
B_c = (B[0] - centroid_x, B[1] - centroid_y)
C_c = (C[0] - centroid_x, C[1] - centroid_y)

triangle = cq.Workplane("XY").polyline([A_c, B_c, C_c]).close()

# Extrude symmetrically about midplane
result = triangle.extrude(thickness, both=True)

result.val().exportStl("MCTS_with_Const.stl")
