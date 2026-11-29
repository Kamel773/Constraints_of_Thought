import cadquery as cq
import math
side_length = 0.61859
head_height = 0.214286
shaft_diameter = 0.321427
shaft_radius = shaft_diameter / 2
shaft_height = 0.75025
# The distance from center to vertex (circumradius) of the hexagon
hex_circumradius = side_length / (2 * math.sin(math.pi / 6))
result = cq.Workplane('XY').polygon(6, 2 * hex_circumradius).extrude(head_height)
result = result.workplane(offset=head_height).circle(shaft_radius).extrude(shaft_height)
result.val().exportStl('MCTS_with_Const.stl')
