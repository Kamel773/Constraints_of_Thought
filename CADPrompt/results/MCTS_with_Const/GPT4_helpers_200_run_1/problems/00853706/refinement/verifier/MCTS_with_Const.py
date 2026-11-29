import cadquery as cq
import math

# The checker error is valid: the previous code used the wrong polygon radius.
# CadQuery's polygon() takes "radius" as the circumscribed circle radius (distance from center to vertex).
# For a regular n-gon with side s, circumscribed radius R = s / (2 * sin(pi/n))

def circumscribed_radius(sides, side_length):
    return side_length / (2 * math.sin(math.pi / sides))

# 1. Base hexagon
hex1_side = 1.15342
hex1_height = 0.249723
hex1_radius = circumscribed_radius(6, hex1_side)

result = (
    cq.Workplane("XY")
    .polygon(6, 2 * hex1_radius)  # diameter = 2 * radius
    .extrude(hex1_height)
)

# 2. Second hexagon, rotated to avoid vertex alignment
hex2_side = 0.865066
hex2_height = 0.199778
hex2_radius = circumscribed_radius(6, hex2_side)
hex2_rotation = 30

result = (
    result.faces(">Z").workplane(centerOption="CenterOfMass")
    .transformed(rotate=(0, 0, hex2_rotation))
    .polygon(6, 2 * hex2_radius)
    .extrude(hex2_height)
)

# 3. Third hexagon, further rotated
hex3_side = 0.576711
hex3_height = 0.099889
hex3_radius = circumscribed_radius(6, hex3_side)
hex3_rotation = 50

result = (
    result.faces(">Z").workplane(centerOption="CenterOfMass")
    .transformed(rotate=(0, 0, hex3_rotation))
    .polygon(6, 2 * hex3_radius)
    .extrude(hex3_height)
)

# 4. Triangle on top, rotated again
# Effective radius is given as 0.228054
tri_radius = 0.228054
tri_height = 0.079911
tri_rotation = 17

result = (
    result.faces(">Z").workplane(centerOption="CenterOfMass")
    .transformed(rotate=(0, 0, tri_rotation))
    .polygon(3, 2 * tri_radius)
    .extrude(tri_height)
)

result.val().exportStl("MCTS_with_Const.stl")
