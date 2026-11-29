import cadquery as cq
import math
side_length = 1.47802
# Circumradius of regular hexagon: R = s / (2 * sin(pi/6)) = s / 1
hex_radius = side_length / (2 * math.sin(math.pi / 6))
# For a regular hexagon, the polygon() function's 'radius' parameter is the distance from center to vertex (circumradius)
hex_prism = cq.Workplane('XY').polygon(6, hex_radius).extrude(0.5)
cyl = cq.Workplane('XY').circle(1.2 / 2).extrude(0.25)
# Place the cylinder on top of the hexagon (at z=0.5)
result = hex_prism.union(cyl.translate((0, 0, 0.5)))
result.val().exportStl("MCTS_with_Const.stl")
