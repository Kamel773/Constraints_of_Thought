import cadquery as cq

length = 0.75
width = 0.042
rect_height = 0.0018
sq1_side = 0.021
sq2_side = 0.0192
depth = width * 20

rect_x0 = 0
rect_y0 = 0
rect_x1 = length
rect_y1 = rect_height

profile = [
    (rect_x0, rect_y0),
    (rect_x1, rect_y0),
    (rect_x1, rect_y1),
    (rect_x1 + sq1_side, rect_y1),
    (rect_x1 + sq1_side, rect_y1 + sq1_side),
    (rect_x1 + sq1_side, rect_y1 + sq1_side + sq2_side),
    (rect_x1 + sq1_side - sq2_side, rect_y1 + sq1_side + sq2_side),
    (rect_x1 + sq1_side - sq2_side, rect_y1 + sq1_side),
    (rect_x1, rect_y1 + sq1_side),
    (rect_x1, rect_y1),
    (rect_x0, rect_y1),
    (rect_x0, rect_y0)
]

result = cq.Workplane("XY").polyline(profile).close().extrude(depth)
result.val().exportStl("MCTS_with_CoT.stl")