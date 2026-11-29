import cadquery as cq
import math

# Parameters
top_length = 0.240157
bottom_length = 0.628103
height = 0.722001
extrude_height = 0.011084
# The top edge is shifted right by this amount relative to the center of the bottom edge
top_shift = 0.009237
# Final translation amount to the left
final_translate = -0.018474

# Calculate the coordinates of the four points of the isosceles trapezium
# Bottom edge is centered at x=0
top_y = height / 2
bottom_y = -height / 2

# Bottom edge
bottom_left_x = -bottom_length / 2
bottom_right_x = bottom_length / 2

# Top edge (center shifted right by top_shift)
top_center_x = top_shift

top_left_x = top_center_x - top_length / 2
top_right_x = top_center_x + top_length / 2

# Points in order: bottom left, bottom right, top right, top left
points = [
    (bottom_left_x, bottom_y),
    (bottom_right_x, bottom_y),
    (top_right_x, top_y),
    (top_left_x, top_y)
]

# Create the sketch and extrude
result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(extrude_height)
    .translate((final_translate, 0, 0))
)

# Export as STL
result.val().exportStl("CoT.stl")
