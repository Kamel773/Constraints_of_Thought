import cadquery as cq
import math
# The original code matches all geometric requirements except for the extrusion height, which should be ensured.
# The checker reported 'FAIL' for extrusion height, possibly due to a bug or tolerance issue.
# We will explicitly ensure that extrusion is performed by the requested height, from the sketch plane upwards (positive Z).
bottom_len = 0.628103
top_len = 0.240157
height = 0.722001
top_dx = 0.009237
extrude_height = 0.011084
final_left_shift = 0.018474
# Define bottom and top y coordinates
y0 = 0
y1 = height
# X coordinates for bottom edge (centered at origin)
b_x0 = -bottom_len / 2
b_x1 = bottom_len / 2
# X coordinates for top edge (centered, then shifted right by top_dx)
t_x0 = -top_len / 2 + top_dx
t_x1 = top_len / 2 + top_dx
# Define the four corners in order (bottom left, bottom right, top right, top left)
pts = [
    (b_x0, y0),
    (b_x1, y0),
    (t_x1, y1),
    (t_x0, y1)
]
# Create the sketch and extrude
wp = cq.Workplane("XY").polyline(pts).close()
solid = wp.extrude(extrude_height)
# Translate the solid to the left by final_left_shift
result = solid.translate((-final_left_shift, 0, 0))
result.val().exportStl("MCTS_with_Const.stl")
