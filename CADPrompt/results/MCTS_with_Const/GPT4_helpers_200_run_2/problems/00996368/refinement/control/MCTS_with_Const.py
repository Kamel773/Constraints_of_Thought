import cadquery as cq

rect_width = 0.399631
rect_height = 0.091591
semi_hex_length = (2/3) * rect_width
semi_hex_max_width = 0.188808
extrude_height = 0.133054

p0 = (0, 0)
p1 = (semi_hex_length, 0)
p2 = (semi_hex_length/6, -semi_hex_max_width)
p3 = (semi_hex_length/2, -semi_hex_max_width)
p4 = (5*semi_hex_length/6, -semi_hex_max_width)
p5 = (semi_hex_length, 0)
p6 = (rect_width, 0)
p7 = (rect_width, rect_height)
p8 = (0, rect_height)

profile = [p0, p1, p4, p3, p2, p0, p8, p7, p6, p0]

result = cq.Workplane("XY").polyline(profile).close().extrude(extrude_height)

result.val().exportStl("MCTS_with_Const.stl")
