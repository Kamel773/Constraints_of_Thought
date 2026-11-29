import cadquery as cq
from cadquery import Workplane
rect = Workplane("XY").rect(0.399631, 0.091591).extrude(0.133054)
hex_width = 0.188808
hex_length = (2/3) * 0.399631
hex_points = [
    (0, 0),
    (hex_width/2, hex_length/4),
    (hex_width, hex_length/2),
    (hex_width/2, 3*hex_length/4),
    (0, hex_length)
]
semi_hex = Workplane("XY").polyline(hex_points).close().extrude(0.133054)
combined = rect.union(semi_hex)
result = combined
result.val().exportStl("MCTS_with_Const.stl")