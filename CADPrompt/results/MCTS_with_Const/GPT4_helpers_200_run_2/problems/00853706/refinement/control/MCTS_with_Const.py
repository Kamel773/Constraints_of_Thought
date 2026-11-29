import cadquery as cq
import math

side1 = 1.15342
height1 = 0.249723
side2 = 0.865066
height2 = 0.199778
side3 = 0.576711
height3 = 0.099889
tri_radius = 0.228054
tri_height = 0.079911

def polygon_radius(n, s):
    return s / (2 * math.sin(math.pi / n))

hex2_rot = 15
hex3_rot = 32
tri_rot = 19

result = cq.Workplane("XY").polygon(6, 2 * polygon_radius(6, side1)).extrude(height1)

result = result.faces(">Z").workplane(centerOption="CenterOfMass").polygon(6, 2 * polygon_radius(6, side2)).rotate((0, 0, 0), (0, 0, 1), hex2_rot).extrude(height2)

result = result.faces(">Z").workplane(centerOption="CenterOfMass").polygon(6, 2 * polygon_radius(6, side3)).rotate((0, 0, 0), (0, 0, 1), hex3_rot).extrude(height3)

result = result.faces(">Z").workplane(centerOption="CenterOfMass").polygon(3, 2 * tri_radius).rotate((0, 0, 0), (0, 0, 1), tri_rot).extrude(tri_height)

result.val().exportStl("MCTS_with_Const.stl")
