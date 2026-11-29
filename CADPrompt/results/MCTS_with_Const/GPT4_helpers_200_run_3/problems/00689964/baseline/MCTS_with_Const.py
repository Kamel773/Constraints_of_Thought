import cadquery as cq
import math
# Hexagon parameters
side_length = 0.61859
extrude_head = 0.214286
# Calculate radius for inscribed hexagon (distance from center to vertex)
hex_radius = side_length
# Shaft parameters
shaft_diameter = 0.321427
extrude_shaft = 0.75025
# Create hexagonal head
result = cq.Workplane('XY').polygon(6, 2 * hex_radius * math.sin(math.pi / 6)).extrude(extrude_head)
# Create shaft beginning at top face of hex head
result = result.workplane(offset=extrude_head).circle(shaft_diameter / 2).extrude(extrude_shaft)
result.val().exportStl("MCTS_with_Const.stl")