import cadquery as cq
import math
# Given dimensions
bottom_length = 0.628103
height = 0.722001
top_length = 0.240157
top_shift = 0.009237
extrude_height = 0.011084
final_x_shift = -0.018474
# Calculate base points
x0 = -bottom_length/2
x1 = bottom_length/2
y0 = 0
x2 = -top_length/2 + top_shift
x3 = top_length/2 + top_shift
y1 = height
# Define vertices in order (bottom left, bottom right, top right, top left)
pts = [
    (x0, y0),     # Bottom left
    (x1, y0),     # Bottom right
    (x3, y1),     # Top right
    (x2, y1)      # Top left
]
result = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
    .extrude(extrude_height)
    .translate((final_x_shift, 0, 0))
)
result.val().exportStl("MCTS_with_Const.stl")