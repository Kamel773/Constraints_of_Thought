import cadquery as cq
import math
side_length = 1.47802
hex_radius = side_length / (2 * math.sin(math.pi / 6))
hexagon = cq.Workplane("XY").polygon(6, 2 * hex_radius).extrude(0.5)
cylinder = cq.Workplane("XY").workplane(offset=0.5).circle(1.2 / 2).extrude(0.25)
result = hexagon.union(cylinder)
result.val().exportStl("MCTS_with_Const.stl")