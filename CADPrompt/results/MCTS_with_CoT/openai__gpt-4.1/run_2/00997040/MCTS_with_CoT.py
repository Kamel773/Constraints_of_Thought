import cadquery as cq

rect_length = 0.75
rect_height = 0.0018
rect_width = 0.042
sq1_side = 0.021
sq2_side = 0.0192
extrude_depth = 0.84

rect_left = 0
rect_right = rect_length
rect_bottom = 0
rect_top = rect_height

sq1_bl_x = rect_length / 2
sq1_bl_y = rect_height
sq1_tl_x = sq1_bl_x
sq1_tl_y = sq1_bl_y + sq1_side
sq1_br_x = sq1_bl_x + sq1_side
sq1_br_y = sq1_bl_y
sq1_tr_x = sq1_br_x
sq1_tr_y = sq1_br_y + sq1_side

sq2_bl_x = sq1_tr_x - sq2_side
sq2_bl_y = sq1_tr_y
sq2_tl_x = sq2_bl_x
sq2_tl_y = sq2_bl_y + sq2_side
sq2_br_x = sq1_tr_x
sq2_br_y = sq1_tr_y
sq2_tr_x = sq2_br_x
sq2_tr_y = sq2_br_y + sq2_side

profile_pts = [
    (rect_left, rect_bottom),
    (rect_right, rect_bottom),
    (rect_right, rect_top),
    (rect_left, rect_top)
]

rect_profile = cq.Workplane("XY").polyline(profile_pts).close()

# Draw first square on top of the rectangle
sq1_profile_pts = [
    (sq1_bl_x, sq1_bl_y),
    (sq1_br_x, sq1_br_y),
    (sq1_tr_x, sq1_tr_y),
    (sq1_tl_x, sq1_tl_y)
]

rect_profile = rect_profile.moveTo(sq1_bl_x, sq1_bl_y).polyline([
    (0, 0),
    (sq1_side, 0),
    (sq1_side, sq1_side),
    (0, sq1_side)
]).close()

# Draw second square on top of first square
rect_profile = rect_profile.moveTo(sq2_bl_x, sq2_bl_y).polyline([
    (0, 0),
    (sq2_side, 0),
    (sq2_side, sq2_side),
    (0, sq2_side)
]).close()

result = rect_profile.extrude(extrude_depth)

result.val().exportStl("MCTS_with_CoT.stl")