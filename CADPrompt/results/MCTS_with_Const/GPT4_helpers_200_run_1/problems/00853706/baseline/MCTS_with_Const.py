import cadquery as cq
import math

# Helper to compute hexagon radius from side length
def hex_radius(side):
    return side / (2 * math.sin(math.pi / 6))

# Helper to compute triangle radius from side length
# For an equilateral triangle: radius = side / (2 * sin(pi/3))
def tri_radius(side):
    return side / (2 * math.sin(math.pi / 3))

# 1. Base hexagon
hex1_side = 1.15342
hex1_height = 0.249723
hex1_radius = hex_radius(hex1_side)

result = (
    cq.Workplane("XY")
    .polygon(6, 2 * hex1_radius)
    .extrude(hex1_height)
)

# 2. Second hexagon, rotated to avoid vertex alignment
hex2_side = 0.865066
hex2_height = 0.199778
hex2_radius = hex_radius(hex2_side)
# Rotate by 360/12 = 30 degrees to offset from first hexagon
hex2_rotation = 30

result = (
    result.faces(" >Z").workplane(centerOption="CenterOfMass")
    .transformed(rotate=(0, 0, hex2_rotation))
    .polygon(6, 2 * hex2_radius)
    .extrude(hex2_height)
)

# 3. Third hexagon, further rotated
hex3_side = 0.576711
hex3_height = 0.099889
hex3_radius = hex_radius(hex3_side)
# Rotate by 30 + 20 = 50 degrees to further offset
hex3_rotation = 50

result = (
    result.faces(" >Z").workplane(centerOption="CenterOfMass")
    .transformed(rotate=(0, 0, hex3_rotation))
    .polygon(6, 2 * hex3_radius)
    .extrude(hex3_height)
)

# 4. Triangle, rotated to avoid alignment
# Given: effective radius of approximately 0.228054 (from user's formula)
tri_radius_value = 0.228054
tri_height = 0.079911
tri_rotation = 17

result = (
    result.faces(" >Z").workplane(centerOption="CenterOfMass")
    .transformed(rotate=(0, 0, tri_rotation))
    .polygon(3, 2 * tri_radius_value)
    .extrude(tri_height)
)

result.val().exportStl("MCTS_with_Const.stl")
