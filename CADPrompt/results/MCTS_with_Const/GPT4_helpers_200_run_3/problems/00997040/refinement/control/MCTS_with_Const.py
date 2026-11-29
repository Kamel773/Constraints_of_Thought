import cadquery as cq

length = 0.75
width = 0.042
rect_height = 0.0018
sq1_side = 0.021
sq2_side = 0.0192
extrude_depth = 0.84

rect_ll = (0.0, 0.0)
rect_lr = (length, 0.0)
rect_ur = (length, rect_height)
rect_ul = (0.0, rect_height)

center_x = length / 2.0
sq1_bl = (center_x, rect_height)
sq1_br = (center_x + sq1_side, rect_height)
sq1_tr = (center_x + sq1_side, rect_height + sq1_side)
sq1_tl = (center_x, rect_height + sq1_side)

sq2_bl = (center_x + sq1_side, rect_height + sq1_side)
sq2_br = (center_x + sq1_side + sq2_side, rect_height + sq1_side)
sq2_tr = (center_x + sq1_side + sq2_side, rect_height + sq1_side + sq2_side)
sq2_tl = (center_x + sq1_side, rect_height + sq1_side + sq2_side)

profile_pts = [
    rect_ll,
    rect_lr,
    rect_ur,
    rect_ul,
    rect_ll,
    sq1_bl,
    sq1_br,
    sq1_tr,
    sq1_tl,
    sq1_bl,
    sq2_bl,
    sq2_br,
    sq2_tr,
    sq2_tl,
    sq2_bl
]

profile_pts = [tuple(map(float, pt)) for pt in profile_pts]

result = (
    cq.Workplane("XY")
    .polyline(profile_pts)
    .close()
    .extrude(extrude_depth)
)

result.val().exportStl("MCTS_with_Const.stl")
