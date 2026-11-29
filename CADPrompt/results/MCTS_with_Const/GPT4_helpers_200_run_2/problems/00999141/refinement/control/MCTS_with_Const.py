import cadquery as cq
import math
bottom_len = 0.628103
top_len = 0.240157
height = 0.722001
top_dx = 0.009237
extrude_height = 0.011084
final_left_shift = 0.018474
y0 = 0
y1 = height
b_x0 = -bottom_len/2
b_x1 = bottom_len/2
t_x0 = -top_len/2 + top_dx
t_x1 = top_len/2 + top_dx
pts = [
    (b_x0, y0),
    (b_x1, y0),
    (t_x1, y1),
    (t_x0, y1)
]
wp = cq.Workplane("XY").polyline(pts).close()
solid = wp.extrude(extrude_height)
result = solid.translate((-final_left_shift, 0, 0))
result.val().exportStl("MCTS_with_Const.stl")
