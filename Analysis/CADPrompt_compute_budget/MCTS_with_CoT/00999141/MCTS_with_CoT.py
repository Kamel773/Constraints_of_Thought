import cadquery as cq
import math

bottom_length = 0.628103
top_length = 0.240157
height = 0.722001
extrude_depth = 0.011084
shift_top_right = 0.009237
final_translate_left = 0.018474

bottom_left = (-bottom_length/2, 0)
bottom_right = (bottom_length/2, 0)

center_x_top = shift_top_right
top_left = (center_x_top - top_length/2, height)
top_right = (center_x_top + top_length/2, height)

points = [
    bottom_left,
    bottom_right,
    top_right,
    top_left,
    bottom_left
]

result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(extrude_depth)
)

result = result.translate((-final_translate_left, 0, 0))

result.val().exportStl("MCTS_with_CoT.stl")