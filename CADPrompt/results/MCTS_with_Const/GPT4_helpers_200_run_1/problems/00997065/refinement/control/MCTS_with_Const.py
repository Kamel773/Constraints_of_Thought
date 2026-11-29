import cadquery as cq
square_len = 1.1056
square_wid = 1.22951
rect_len = 1.76342
rect_wid = 0.368852
rect_height = rect_wid * 2
extrude_depth = 0.122951
half_square_len = square_len / 2
half_square_wid = square_wid / 2
half_rect_len = rect_len / 2
half_rect_height = rect_height / 2
wp = cq.Workplane("XY")
# Draw the main square
profile = wp.rect(square_len, square_wid)
# Left rectangle (centered vertically, attached to left edge)
left_cx = -half_square_len - half_rect_len
left_cy = 0
profile = profile.moveTo(left_cx, left_cy).rect(rect_len, rect_height)
# Right rectangle (centered vertically, attached to right edge)
right_cx = half_square_len + half_rect_len
right_cy = 0
profile = profile.moveTo(right_cx, right_cy).rect(rect_len, rect_height)
# Extrude the closed profile
result = profile.extrude(extrude_depth)
result.val().exportStl("MCTS_with_Const.stl")
