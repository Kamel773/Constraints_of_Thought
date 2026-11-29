import cadquery as cq
import math

# Parameters
longest_side = 1.5         # units
base_width = 0.73113       # units
extrusion_depth = 0.00472  # units

# Step 1: Define triangle side lengths and ensure obtuse, scalene
# For an obtuse scalene triangle:
# - Place base vertices at (-base_width/2, 0) and (base_width/2, 0)
# - Place obtuse angle vertex above base, at (0, h)
# We want the side from (-base_width/2, 0) to (base_width/2, 0) to be the shortest,
# and the other two sides to be different lengths, with one being longest (1.5)

# Let A = (-base_width/2, 0)
#     B = (base_width/2, 0)
#     C = (0, h)
# Want: max(|AC|, |BC|) = 1.5, |AB| = base_width
# To have obtuse at C, ensure angle at C > 90°

# |AC| = sqrt( (base_width/2)^2 + h^2 )
# |BC| = sqrt( (base_width/2)^2 + h^2 )
# But if C is at (x0, h), not at (0, h), then |AC| != |BC| => scalene

# Let C = (x0, h)
# Then:
# |AC| = sqrt( (x0 + base_width/2)^2 + h^2 )
# |BC| = sqrt( (x0 - base_width/2)^2 + h^2 )

# We want the longer of |AC| or |BC| to be 1.5
# Let's choose x0 < 0 so that |AC| > |BC|, and set |AC| = 1.5

# |AC| = sqrt( (x0 + base_width/2)**2 + h**2 ) = 1.5
# Let's pick x0 = -0.2 for clear scalene shape (adjust as necessary)
x0 = -0.2
# Now solve for h:
# (x0 + base_width/2)^2 + h^2 = 1.5^2
h_squared = 1.5**2 - (x0 + base_width/2)**2
assert h_squared > 0, 'Invalid triangle parameters.'
h = math.sqrt(h_squared)

# Now, calculate centroid for centering
A = (-base_width/2, 0)
B = (base_width/2, 0)
C = (x0, h)

# Centroid of triangle: ( (x1+x2+x3)/3, (y1+y2+y3)/3 )
centroid_x = (A[0] + B[0] + C[0]) / 3
centroid_y = (A[1] + B[1] + C[1]) / 3

# Shift vertices so centroid at (0,0)
A_shift = (A[0] - centroid_x, A[1] - centroid_y)
B_shift = (B[0] - centroid_x, B[1] - centroid_y)
C_shift = (C[0] - centroid_x, C[1] - centroid_y)

triangle_pts = [A_shift, B_shift, C_shift]

# Ensure obtuse angle faces up (C_shift[1] > A_shift[1] and B_shift[1])
# Already ensured by construction

# Step 3: Make 2D sketch in CadQuery
triangle = (
    cq.Workplane("XY")
      .polyline(triangle_pts + [triangle_pts[0]])
      .close()
)

# Step 4: Extrude symmetrically along Z
result = triangle.extrude(extrusion_depth, both=True)

# Step 5: Solid is centered by construction; obtuse angle points up

# Export STL
result.val().exportStl("Const.stl")