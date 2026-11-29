import cadquery as cq
import math
# Parameters
side_length = 0.61859
head_height = 0.214286
shaft_diameter = 0.321427
shaft_radius = shaft_diameter / 2
shaft_height = 0.75025
# The polygon() function in CadQuery takes the distance across flats (the chord between two opposite faces)
# For a regular hexagon, the distance across flats is 2*side_length*cos(pi/6) = side_length * sqrt(3)
# But CadQuery's polygon(n, diameter) uses the circle diameter that passes through the vertices
hex_flat_to_flat = side_length * math.sqrt(3)
hex_vertex_diameter = side_length / math.sin(math.pi/6)  # diameter = s / sin(pi/n); n=6
# Create the hex head
result = cq.Workplane('XY').polygon(6, hex_vertex_diameter).extrude(head_height)
# Create the shaft on top of the hex head
result = result.faces('>Z').workplane().circle(shaft_radius).extrude(shaft_height)
result.val().exportStl('MCTS_with_Const.stl')
