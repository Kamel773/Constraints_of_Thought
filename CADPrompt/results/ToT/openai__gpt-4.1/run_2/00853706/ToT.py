import cadquery as cq
import math

# Parameters
hex1_side = 1.15342
hex2_side = 0.865066
hex3_side = 0.576711
tri_side = 0.394978  # Calculated below
tol = 1e-6

# Hexagon effective radius = side / (2 * sin(pi/6)) = side / sin(30°) = side / 0.5 = 2*side
# But that's not correct: the distance from center to vertex for a regular hexagon is just the side length.
# For triangle (equilateral):
# r = a / (2 * sin(pi/3)) = a / sin(60°) = a / 0.8660254
# Given r = 0.228054, a = r * 0.8660254 = 0.228054 * 0.8660254 ≈ 0.197442
# However, for the triangle, the 'effective radius' is probably meant as the distance from center to vertex,
# which is side / (2 * sin(pi/3)) = side / 0.8660254
# So, side = 0.228054 * 0.8660254 = 0.197442

tri_radius = 0.228054
tri_side = tri_radius * 0.8660254

# Heights
hex1_h = 0.249723
hex2_h = 0.199778
hex3_h = 0.099889
tri_h = 0.079911

# Rotation angles (in degrees) for misalignment
hex2_rot = 10
hex3_rot = 23
tri_rot = 42

# Create the base hexagon
result = (
    cq.Workplane("XY")
    .polygon(6, 2*hex1_side*math.sin(math.pi/6))  # hexagon, side to circumscribed radius
    .extrude(hex1_h)
)

# Second hexagon on top, slightly rotated
result = (
    result.faces('>Z')
    .workplane()
    .transformed(rotate=(0, 0, hex2_rot))
    .polygon(6, 2*hex2_side*math.sin(math.pi/6))
    .extrude(hex2_h)
)

# Third hexagon on top, rotated differently
result = (
    result.faces('>Z')
    .workplane()
    .transformed(rotate=(0, 0, hex3_rot))
    .polygon(6, 2*hex3_side*math.sin(math.pi/6))
    .extrude(hex3_h)
)

# Triangle on top, rotated
result = (
    result.faces('>Z')
    .workplane()
    .transformed(rotate=(0, 0, tri_rot))
    .polygon(3, tri_radius*2)
    .extrude(tri_h)
)

# Export to STL
result.val().exportStl("ToT.stl")