import cadquery as cq
import math
# Hexagon parameters
side_length = 0.61859
extrude_head = 0.214286
# For a regular hexagon, the distance between two opposite vertices is 2 * side_length
# The circumscribed radius is side_length
# To get the correct side length, use polygon(6, radius) where radius = side_length
# Shaft parameters
shaft_diameter = 0.321427
extrude_shaft = 0.75025
# Create hexagonal head with correct side length
result = cq.Workplane('XY').polygon(6, side_length).extrude(extrude_head)
# Create shaft, union with head (single solid)
result = result.faces('>Z').workplane().circle(shaft_diameter / 2).extrude(extrude_shaft)
result.val().exportStl("MCTS_with_Const.stl")
