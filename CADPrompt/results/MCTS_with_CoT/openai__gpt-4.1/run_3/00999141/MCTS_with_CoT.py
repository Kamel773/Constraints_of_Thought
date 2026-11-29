import cadquery as cq
import math
bottom_length = 0.628103
top_length = 0.240157
height = 0.722001
top_shift = 0.009237
extrusion_height = 0.011084
center_shift = -0.018474
bl = bottom_length
tl = top_length
h = height
ts = top_shift
b_y = 0
t_y = h
b_x0 = -bl/2
b_x1 = bl/2
t_x0 = -tl/2 + ts
t_x1 = tl/2 + ts
pts = [(b_x0, b_y), (b_x1, b_y), (t_x1, t_y), (t_x0, t_y)]
result = cq.Workplane('XY').polyline(pts).close().extrude(extrusion_height).translate((center_shift, 0, 0))
result.val().exportStl("MCTS_with_CoT.stl")