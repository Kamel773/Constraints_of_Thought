import cadquery as cq
import math
bottom_length = 0.628103
height = 0.722001
top_length = 0.240157
top_shift = 0.009237
extrude_height = 0.011084
final_x_shift = -0.018474
x0 = -bottom_length/2
y0 = 0
x1 = bottom_length/2
y1 = 0
x2 = -top_length/2 + top_shift
y2 = height
x3 = top_length/2 + top_shift
y3 = height
pts = [
    (x0, y0),
    (x1, y1),
    (x3, y3),
    (x2, y2)
]
result = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
    .extrude(extrude_height)
    .translate((final_x_shift, 0, 0))
)
result.val().exportStl("MCTS_with_Const.stl")
