import cadquery as cq
import math
side_length = 0.61859
extrude_head = 0.214286
shaft_diameter = 0.321427
extrude_shaft = 0.75025
# Calculate the radius of the circumscribed circle for the hexagon (distance from center to vertex)
hex_radius = side_length
# Create hexagonal head
result = cq.Workplane('XY').polygon(6, hex_radius).extrude(extrude_head)
# Create shaft beginning at top face of hex head
result = result.workplane(offset=extrude_head).circle(shaft_diameter / 2).extrude(extrude_shaft)
result.val().exportStl("MCTS_with_Const.stl")