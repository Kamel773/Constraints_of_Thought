import cadquery as cq

length = 0.75
width = 0.042
rect_height = 0.0018
sq1_side = 0.021
sq2_side = 0.0192
extrude_depth = 0.84

rect_ll = (0, 0)
rect_lr = (length, 0)
rect_ur = (length, rect_height)
rect_ul = (0, rect_height)

center_x = length / 2.0
sq1_br = rect_ur
sq1_bl = (center_x, rect_height)
sq1_tr = (sq1_br[0], sq1_br[1] + sq1_side)
sq1_tl = (sq1_bl[0], sq1_bl[1] + sq1_side)

sq2_br = sq1_tr
sq2_bl = (sq2_br[0] - sq2_side, sq2_br[1])
sq2_tr = (sq2_br[0], sq2_br[1] + sq2_side)
sq2_tl = (sq2_bl[0], sq2_bl[1] + sq2_side)

profile_pts = [
    rect_ll,
    rect_lr,
    rect_ur,
    sq1_tr,
    sq2_tr,
    sq2_tl,
    sq2_bl,
    sq1_tl,
    sq1_bl,
    rect_ul,
    rect_ll
]

result = (
    cq.Workplane("XY")
    .polyline(profile_pts)
    .close()
    .extrude(extrude_depth)
)

result.val().exportStl("MCTS_with_Const.stl")