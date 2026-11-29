import cadquery as cq
import math
# Hexagon parameters
hex_side = 0.61859
hex_extrude = 0.214286
# Circle (shaft) parameters
circle_diameter = 0.321427
shaft_extrude = 0.75025
# Calculate hexagon radius (distance from center to vertex)
hex_radius = hex_side / (2 * math.sin(math.pi / 6))
# Draw hexagonal head
hex_head = cq.Workplane("XY").polygon(6, 2 * hex_radius).extrude(hex_extrude)
# Draw shaft on top of head
shaft = (
    hex_head.faces(">Z")
    .workplane(centerOption="CenterOfBoundBox")
    .circle(circle_diameter / 2)
    .extrude(shaft_extrude)
)
# Export the final result
shaft.val().exportStl("MCTS_with_CoT.stl")