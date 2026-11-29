import cadquery as cq
import math
bottom_len = 0.628103
top_len = 0.240157
height = 0.722001
extrude_thickness = 0.011084
top_shift = 0.009237
center_shift = 0.018474
bottom_center_x = 0.0
bottom_center_y = 0.0
top_center_x = top_shift
top_center_y = height
bl_x = bottom_center_x - bottom_len/2
bl_y = bottom_center_y
br_x = bottom_center_x + bottom_len/2
br_y = bottom_center_y
tr_x = top_center_x + top_len/2
tr_y = top_center_y
tl_x = top_center_x - top_len/2
tl_y = top_center_y
points = [
    (bl_x, bl_y),
    (br_x, br_y),
    (tr_x, tr_y),
    (tl_x, tl_y)
]
result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(extrude_thickness)
    .translate((-center_shift, 0, 0))
)
result.val().exportStl("MCTS_with_CoT.stl")