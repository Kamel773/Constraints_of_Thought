import cadquery as cq
import math

# Trapezium parameters
bottom_length = 0.628103
top_length = 0.240157
height = 0.722001
extrude_thickness = 0.011084
x_shift_top = 0.009237  # top edge is shifted slightly right
final_left_shift = 0.018474

# Calculate the coordinates of the 4 points (A, B, C, D) in the 2D sketch
# Place bottom edge center at (0, 0), running from A to B
a_x = -bottom_length / 2
b_x = bottom_length / 2
a = (a_x, 0)
b = (b_x, 0)

# Top edge is horizontally centered, but shifted right by x_shift_top
top_center_x = x_shift_top
top_half = top_length / 2
# C (left top), D (right top)
c = (top_center_x - top_half, height)
d = (top_center_x + top_half, height)

# Build the 2D sketch
result = (
    cq.Workplane('XY')
    .polyline([a, b, d, c])
    .close()
    .extrude(extrude_thickness)
    .translate((-final_left_shift, 0, 0))
)

# Export as STL
result.val().exportStl("CoT.stl")
