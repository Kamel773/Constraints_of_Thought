import cadquery as cq
import math

def hex_radius(side):
    return side / (2 * math.sin(math.pi / 6))

def tri_radius_from_side(side):
    return side / (2 * math.sin(math.pi / 3))

hex1_side = 1.15342
hex1_height = 0.249723
hex1_radius = hex1_side / (2 * math.sin(math.pi / 6))

result = (
    cq.Workplane("XY")
    .polygon(6, 2 * hex1_radius)
    .extrude(hex1_height)
)

hex2_side = 0.865066
hex2_height = 0.199778
hex2_radius = hex2_side / (2 * math.sin(math.pi / 6))
hex2_rotation = 30

result = (
    result.faces(">Z").workplane(centerOption="CenterOfMass")
    .transformed(rotate=(0, 0, hex2_rotation))
    .polygon(6, 2 * hex2_radius)
    .extrude(hex2_height)
)

hex3_side = 0.576711
hex3_height = 0.099889
hex3_radius = hex3_side / (2 * math.sin(math.pi / 6))
hex3_rotation = 50

result = (
    result.faces(">Z").workplane(centerOption="CenterOfMass")
    .transformed(rotate=(0, 0, hex3_rotation))
    .polygon(6, 2 * hex3_radius)
    .extrude(hex3_height)
)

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
