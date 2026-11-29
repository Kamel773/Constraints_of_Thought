import cadquery as cq
import math
# Trapezium parameters
bottom_len = 0.628103
top_len = 0.240157
height = 0.722001
top_center_shift = 0.009237
extrude_height = 0.011084
final_left_shift = 0.018474
# Calculate bottom edge endpoints (centered at origin)
x0 = -bottom_len/2
y0 = 0
x1 = bottom_len/2
y1 = 0
# Calculate top edge endpoints (centered, shifted right)
x2_center = top_center_shift
x2 = x2_center - top_len/2
y2 = height
x3 = x2_center + top_len/2
y3 = height
# Create 2D sketch of trapezium
sketch = (
    cq.Workplane("XY")
    .polyline([
        (x0, y0),
        (x1, y1),
        (x3, y3),
        (x2, y2),
        (x0, y0)
    ])
    .close()
)
# Extrude to 3D
solid = sketch.extrude(extrude_height)
# Translate to the left to center properly
result = solid.translate((-final_left_shift, 0, 0))
# Export to STL
result.val().exportStl("MCTS_with_Const.stl")