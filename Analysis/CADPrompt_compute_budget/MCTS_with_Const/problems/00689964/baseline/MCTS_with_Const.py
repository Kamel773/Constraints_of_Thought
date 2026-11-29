import cadquery as cq
import math
side_length = 0.61859
head_height = 0.214286
total_shaft_length = 0.75025
shaft_diameter = 0.321427
hex_radius = side_length / (2 * math.sin(math.pi / 6))
hex_head = cq.Workplane("XY").polygon(6, 2 * hex_radius).extrude(head_height)
shaft = (
    cq.Workplane("XY")
    .circle(shaft_diameter / 2)
    .extrude(total_shaft_length)
)
result = hex_head.union(shaft.translate((0, 0, head_height)))
result.val().exportStl("MCTS_with_Const.stl")