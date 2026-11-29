import cadquery as cq
import math
side_length = 1.47802
hex_radius = side_length / (2 * math.sin(math.pi / 6))
hex_prism = cq.Workplane('XY').polygon(6, 2 * hex_radius).extrude(0.5)
cyl = cq.Workplane('XY').circle(1.2 / 2).extrude(0.25)
result = hex_prism.union(cyl.translate((0, 0, 0.5)))
result.val().exportStl("MCTS_with_Const.stl")