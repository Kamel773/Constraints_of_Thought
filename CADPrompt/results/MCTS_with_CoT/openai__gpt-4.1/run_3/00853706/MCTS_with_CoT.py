import cadquery as cq
import math

# Hexagon parameters
hex1_side = 1.15342
hex2_side = 0.865066
hex3_side = 0.576711
hex1_height = 0.249723
hex2_height = 0.199778
hex3_height = 0.099889

# Triangle parameters
# Effective radius is given as 0.228054, but double-check with s/(2*sin(pi/3)) for a triangle:
# For an equilateral triangle, circumradius R = s/(sqrt(3))
tri_effective_radius = 0.228054
tri_height = 0.079911

# Misalignment angles (degrees)
hex2_angle = 13
hex3_angle = 27
tri_angle = 41

# Helper to calculate polygon radius from side length
def poly_radius(n, side):
    return side / (2 * math.sin(math.pi / n))

# Create base hexagon
result = (
    cq.Workplane("XY")
    .polygon(6, 2 * poly_radius(6, hex1_side))
    .extrude(hex1_height)
)

# Second hexagon (slightly rotated)
result = (
    result.faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .transformed(rotate=(0, 0, hex2_angle))
    .polygon(6, 2 * poly_radius(6, hex2_side))
    .extrude(hex2_height)
)

# Third hexagon (rotated more)
result = (
    result.faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .transformed(rotate=(0, 0, hex3_angle))
    .polygon(6, 2 * poly_radius(6, hex3_side))
    .extrude(hex3_height)
)

# Triangle (rotated again)
result = (
    result.faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .transformed(rotate=(0, 0, tri_angle))
    .polygon(3, 2 * tri_effective_radius)
    .extrude(tri_height)
)

result.val().exportStl("MCTS_with_CoT.stl")