import cadquery as cq

rect_length = 0.75
rect_height = 0.0018
rect_width = 0.042
sq1_side = 0.021
sq2_side = 0.0192
extrude_depth = 0.84

wp = cq.Workplane("XY")

rect_bl = (0, 0)
rect_br = (rect_length, 0)
rect_tr = (rect_length, rect_height)
rect_tl = (0, rect_height)

rect_cx = rect_length / 2

sq1_bl = (rect_cx, rect_height)
sq1_tl = (rect_cx, rect_height + sq1_side)
sq1_tr = (rect_length, rect_height + sq1_side)
sq1_br = (rect_length, rect_height)

sq2_bl = (rect_length - sq2_side, rect_height + sq1_side)
sq2_tl = (rect_length - sq2_side, rect_height + sq1_side + sq2_side)
sq2_tr = (rect_length, rect_height + sq1_side + sq2_side)
sq2_br = (rect_length, rect_height + sq1_side)

# Ensure all points are 2D tuples
pts = [
    rect_bl,
    rect_br,
    rect_tr,
    sq1_br,
    sq1_tr,
    sq2_br,
    sq2_tr,
    sq2_tl,
    sq2_bl,
    sq1_tl,
    sq1_bl,
    rect_tl
]

profile = wp.polyline(pts).close()
solid = profile.extrude(extrude_depth)

solid.val().exportStl("MCTS_with_CoT.stl")