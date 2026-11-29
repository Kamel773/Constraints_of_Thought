import cadquery as cq
rect_length = 0.75
rect_height = 0.0018
rect_width = 0.042
extrude_depth = 0.84
sq1_side = 0.021
sq2_side = 0.0192
# Rectangle base: from (0,0) to (rect_length, rect_height)
# Square 1: bottom right at (rect_length, rect_height), bottom left at (rect_length/2, rect_height)
# Square 2: bottom right at (rect_length, rect_height + sq1_side), top right at (rect_length, rect_height + sq1_side + sq2_side)
pts = [
    (0.0, 0.0),  # bottom left of rectangle
    (rect_length, 0.0),  # bottom right of rectangle
    (rect_length, rect_height),  # top right of rectangle / bottom right of sq1
    (rect_length, rect_height + sq1_side),  # top right of sq1 / bottom right of sq2
    (rect_length - sq2_side, rect_height + sq1_side),  # bottom left of sq2
    (rect_length - sq2_side, rect_height + sq1_side + sq2_side),  # top left of sq2
    (rect_length, rect_height + sq1_side + sq2_side),  # top right of sq2
    (rect_length, rect_height + sq1_side),  # back to top right of sq1
    (rect_length / 2, rect_height + sq1_side),  # top left of sq1
    (rect_length / 2, rect_height),  # bottom left of sq1
    (0.0, rect_height),  # top left of rectangle
    (0.0, 0.0)
]
profile = cq.Workplane("XY").polyline(pts).close()
result = profile.extrude(extrude_depth)
result.val().exportStl("MCTS_with_Const.stl")
