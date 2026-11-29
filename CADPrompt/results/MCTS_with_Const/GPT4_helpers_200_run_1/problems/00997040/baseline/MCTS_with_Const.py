import cadquery as cq
rect_length = 0.75
rect_height = 0.0018
extrude_depth = 0.84
sq1_side = 0.021
sq2_side = 0.0192
pts = [
    (0.0, 0.0),
    (rect_length, 0.0),
    (rect_length, rect_height),
    (rect_length, rect_height + sq1_side),
    (rect_length - sq2_side, rect_height + sq1_side),
    (rect_length - sq2_side, rect_height + sq1_side + sq2_side),
    (rect_length, rect_height + sq1_side + sq2_side),
    (rect_length, rect_height + sq1_side),
    (rect_length / 2, rect_height + sq1_side),
    (rect_length / 2, rect_height),
    (0.0, rect_height),
    (0.0, 0.0)
]
profile = cq.Workplane("XY").polyline(pts).close()
result = profile.extrude(extrude_depth)
result.val().exportStl("MCTS_with_Const.stl")