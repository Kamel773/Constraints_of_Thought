import cadquery as cq
import math

# Step 1: Define triangle side lengths
side_a = 1.5      # Longest side
side_b = 0.9
side_c = 0.73113
thickness = 0.00472

# Step 2: Compute triangle vertices
# Place vertex1 at (0, 0), vertex2 at (side_a, 0)
# Find vertex3 (x, y) such that:
#   distance(vertex1, vertex3) == side_c
#   distance(vertex2, vertex3) == side_b

# Let vertex1 = (0, 0), vertex2 = (side_a, 0)
# Let vertex3 = (x, y)
# Then:
#   x^2 + y^2 = side_c^2
#   (x - side_a)^2 + y^2 = side_b^2
# Subtract:
#   (x - side_a)^2 - x^2 = side_b^2 - side_c^2
#   x^2 - 2*side_a*x + side_a^2 - x^2 = side_b^2 - side_c^2
#   -2*side_a*x + side_a^2 = side_b^2 - side_c^2
#   x = (side_a^2 - (side_b^2 - side_c^2)) / (2*side_a)
x_num = side_a**2 - (side_b**2 - side_c**2)
x_den = 2 * side_a
x3 = x_num / x_den
y3_sq = side_c**2 - x3**2
if y3_sq < 0:
    raise ValueError("Invalid triangle dimensions: y3^2 < 0")
y3 = math.sqrt(y3_sq)
vertex1 = (0, 0)
vertex2 = (side_a, 0)
vertex3 = (x3, y3)

# Step 3: Orient the triangle so that its obtuse angle faces +Y
# Find the angles and ensure the obtuse angle (largest) is at vertex3 and points +Y
# Compute centroid
centroid_x = (vertex1[0] + vertex2[0] + vertex3[0]) / 3
centroid_y = (vertex1[1] + vertex2[1] + vertex3[1]) / 3

# Find the angles at each vertex using Law of Cosines
def angle(a, b, c):
    # angle opposite side a, given sides a, b, c
    return math.acos((b**2 + c**2 - a**2)/(2*b*c))
angle1 = math.degrees(angle(side_a, side_b, side_c))  # at vertex1
angle2 = math.degrees(angle(side_b, side_c, side_a))  # at vertex2
angle3 = math.degrees(angle(side_c, side_a, side_b))  # at vertex3

# The obtuse angle is the largest one
angles = [angle1, angle2, angle3]
obtuse_idx = angles.index(max(angles))
vertices = [vertex1, vertex2, vertex3]

# We want the obtuse angle to be at vertex3
if obtuse_idx != 2:
    # Reorder vertices so that obtuse angle is at vertex3
    # Shift so that vertex3 is the obtuse vertex
    vertices = vertices[(obtuse_idx+1)%3:] + vertices[:(obtuse_idx+1)%3]
    vertex1, vertex2, vertex3 = vertices

# Now, check the direction from centroid to obtuse vertex (vertex3)
centroid = (
    (vertex1[0] + vertex2[0] + vertex3[0]) / 3,
    (vertex1[1] + vertex2[1] + vertex3[1]) / 3
)
vec_obtuse = (vertex3[0] - centroid[0], vertex3[1] - centroid[1])
# If the Y component is not positive, reflect triangle vertically
if vec_obtuse[1] < 0:
    vertex1 = (vertex1[0], -vertex1[1])
    vertex2 = (vertex2[0], -vertex2[1])
    vertex3 = (vertex3[0], -vertex3[1])

# Step 4: Center the triangle at the origin
centroid_x = (vertex1[0] + vertex2[0] + vertex3[0]) / 3
centroid_y = (vertex1[1] + vertex2[1] + vertex3[1]) / 3
vertex1 = (vertex1[0] - centroid_x, vertex1[1] - centroid_y)
vertex2 = (vertex2[0] - centroid_x, vertex2[1] - centroid_y)
vertex3 = (vertex3[0] - centroid_x, vertex3[1] - centroid_y)

# Step 5: Create 2D triangle and extrude
triangle_wire = cq.Workplane("XY").polyline([vertex1, vertex2, vertex3, vertex1]).close()
solid = triangle_wire.extrude(thickness)

# Export
solid.val().exportStl("Const.stl")