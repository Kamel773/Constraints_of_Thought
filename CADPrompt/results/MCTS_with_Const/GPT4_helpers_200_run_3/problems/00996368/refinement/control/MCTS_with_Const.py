import cadquery as cq
rect_width = 0.399631
rect_height = 0.091591
extrude_height = 0.133054
hex_length = (2/3) * rect_width
hex_max_width = 0.188808
profile_points = [
    (0, 0),
    (hex_length, 0),
    (hex_length * 3/4, -hex_max_width/2),
    (hex_length/2, -hex_max_width),
    (hex_length/4, -hex_max_width/2),
    (0, 0),
    (0, rect_height),
    (rect_width, rect_height),
    (rect_width, 0)
]
profile = cq.Workplane("XY").polyline(profile_points).close()
result = profile.extrude(extrude_height)
result.val().exportStl("MCTS_with_Const.stl")