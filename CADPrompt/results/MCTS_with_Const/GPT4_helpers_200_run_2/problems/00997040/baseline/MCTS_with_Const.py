import cadquery as cq
rect_length = 0.75
rect_height = 0.0018
rect_width = 0.042
square1_side = 0.021
square2_side = 0.0192
extrude_depth = 0.84
# Rectangle
pts = [
    (0, 0),
    (rect_length, 0),
    (rect_length, rect_height),
    (rect_length / 2, rect_height),
    (rect_length / 2, rect_height + square1_side),
    (rect_length, rect_height + square1_side),
    (rect_length, rect_height),
    (rect_length, rect_height + square1_side),
    (rect_length, rect_height + square1_side + square2_side),
    (rect_length - square2_side, rect_height + square1_side + square2_side),
    (rect_length - square2_side, rect_height + square1_side),
    (rect_length, rect_height + square1_side),
    (rect_length / 2, rect_height + square1_side),
    (rect_length / 2, rect_height),
    (0, rect_height),
    (0, 0)
]
# Remove duplicate and out-of-order points
profile = [
    (0, 0),
    (rect_length, 0),
    (rect_length, rect_height),
    (rect_length, rect_height + square1_side),
    (rect_length, rect_height + square1_side + square2_side),
    (rect_length - square2_side, rect_height + square1_side + square2_side),
    (rect_length - square2_side, rect_height + square1_side),
    (rect_length / 2, rect_height + square1_side),
    (rect_length / 2, rect_height),
    (0, rect_height),
    (0, 0)
]
result = cq.Workplane("XY").polyline(profile).close().extrude(extrude_depth)
result.val().exportStl("MCTS_with_Const.stl")