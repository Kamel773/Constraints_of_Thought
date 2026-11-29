import cadquery as cq
import math

def regular_polygon(workplane, side_length, n_sides, rotation_deg=0):
    r = side_length / (2 * math.sin(math.pi / n_sides))
    return workplane.polygon(n_sides, 2 * r * math.sin(math.pi / n_sides)).rotate((0, 0, 0), (0, 0, 1), rotation_deg)

hex1_side = 1.15342
hex1_height = 0.249723
result = regular_polygon(cq.Workplane("XY"), hex1_side, 6, rotation_deg=0).extrude(hex1_height)

hex2_side = 0.865066
hex2_height = 0.199778
hex2_rotation = 360/6/2
result = result.faces("<Z").workplane()\
    .center(0, 0)\
    .polygon(6, 2 * (hex2_side / (2 * math.sin(math.pi / 6))) * math.sin(math.pi / 6))\
    .rotate((0,0,0), (0,0,1), hex2_rotation)\
    .extrude(hex2_height)

hex3_side = 0.576711
hex3_height = 0.099889
hex3_rotation = 20
result = result.faces("<Z").workplane()\
    .center(0, 0)\
    .polygon(6, 2 * (hex3_side / (2 * math.sin(math.pi / 6))) * math.sin(math.pi / 6))\
    .rotate((0,0,0), (0,0,1), hex3_rotation)\
    .extrude(hex3_height)

tri_radius = 0.228054
tri_height = 0.079911
tri_sides = 3
tri_rotation = 17
result = result.faces("<Z").workplane()\
    .center(0, 0)\
    .polygon(tri_sides, 2 * tri_radius * math.sin(math.pi / tri_sides))\
    .rotate((0,0,0), (0,0,1), tri_rotation)\
    .extrude(tri_height)

result.val().exportStl("MCTS_with_Const.stl")