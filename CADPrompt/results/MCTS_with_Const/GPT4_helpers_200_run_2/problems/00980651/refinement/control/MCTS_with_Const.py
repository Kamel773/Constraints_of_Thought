import cadquery as cq
import math
hex_side = 1.47802
hex_sides = 6
hex_height = 0.5
dia_cyl = 1.2
ht_cyl = 0.25
hex_radius = hex_side / (2 * math.sin(math.pi / hex_sides))
hexagon = cq.Workplane("XY").polygon(hex_sides, 2 * hex_radius).extrude(hex_height)
cylinder = cq.Workplane("XY").circle(dia_cyl / 2).extrude(ht_cyl).translate((0, 0, hex_height))
result = hexagon.union(cylinder)
result.val().exportStl("MCTS_with_Const.stl")