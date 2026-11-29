import cadquery as cq
rect_length = 0.75
rect_height = 0.0018
rect_width = 0.042
extrude_depth = rect_width * 20
sq1_side = 0.021
sq2_side = 0.0192
p0 = (0.0, 0.0)
p1 = (rect_length, 0.0)
p2 = (rect_length, rect_height)
p3 = (0.0, rect_height)
sq1_bl = (rect_length / 2, rect_height)
sq1_tl = (rect_length / 2, rect_height + sq1_side)
sq1_tr = (rect_length, rect_height + sq1_side)
sq2_bl = (rect_length - sq2_side, rect_height + sq1_side)
sq2_tl = (rect_length - sq2_side, rect_height + sq1_side + sq2_side)
sq2_tr = (rect_length, rect_height + sq1_side + sq2_side)
pts = [p0, p1, p2, sq1_tr, sq2_tr, sq2_tl, sq2_bl, sq1_tl, sq1_bl, p3]
profile = cq.Workplane("XY").polyline(pts).close()
result = profile.extrude(extrude_depth)
result.val().exportStl("MCTS_with_Const.stl")