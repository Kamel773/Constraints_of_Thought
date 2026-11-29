import cadquery as cq

rect_length = 0.75
rect_height = 0.0018
rect_width = 0.042
square1_side = 0.021
square2_side = 0.0192
extrude_depth = 0.84

x0, y0 = 0, 0
x1, y1 = rect_length, 0
x2, y2 = rect_length, rect_height
x3, y3 = 0, rect_height

sq1_bl_x, sq1_bl_y = rect_length / 2, rect_height
sq1_br_x, sq1_br_y = rect_length, rect_height
sq1_tr_x, sq1_tr_y = rect_length, rect_height + square1_side
sq1_tl_x, sq1_tl_y = rect_length / 2, rect_height + square1_side

sq2_bl_x, sq2_bl_y = sq1_tr_x - square2_side, sq1_tr_y
sq2_br_x, sq2_br_y = sq1_tr_x, sq1_tr_y
sq2_tr_x, sq2_tr_y = sq1_tr_x, sq1_tr_y + square2_side
sq2_tl_x, sq2_tl_y = sq1_tr_x - square2_side, sq1_tr_y + square2_side

profile = [
    (x0, y0),
    (x1, y1),
    (x2, y2),
    (sq1_br_x, sq1_br_y),
    (sq1_tr_x, sq1_tr_y),
    (sq2_br_x, sq2_br_y),
    (sq2_tr_x, sq2_tr_y),
    (sq2_tl_x, sq2_tl_y),
    (sq2_bl_x, sq2_bl_y),
    (sq1_tl_x, sq1_tl_y),
    (sq1_bl_x, sq1_bl_y),
    (x3, y3)
]

# Remove consecutive duplicate points to avoid zero-length segments
profile_no_duplicates = [profile[0]]
for pt in profile[1:]:
    if pt != profile_no_duplicates[-1]:
        profile_no_duplicates.append(pt)
# Make sure the last point before .close() is not the same as the first
if profile_no_duplicates[0] == profile_no_duplicates[-1]:
    profile_no_duplicates = profile_no_duplicates[:-1]

result = cq.Workplane("XY").polyline(profile_no_duplicates).close().extrude(extrude_depth)
result.val().exportStl("MCTS_with_Const.stl")