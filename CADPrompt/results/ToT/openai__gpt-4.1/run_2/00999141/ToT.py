import cadquery as cq
import math

# Trapezium parameters
bottom_length = 0.628103
top_length = 0.240157
height = 0.722001
base_angle_deg = 70.0
extrude_height = 0.011084
shift_top_x = 0.009237
final_translate_x = -0.018474

# Calculate x positions of the four points
# Bottom edge is centered at (0, 0)
bottom_left_x = -bottom_length / 2
bottom_right_x = bottom_length / 2
bottom_y = 0.0

# Top edge is horizontally centered and shifted to the right by shift_top_x
top_center_x = shift_top_x
top_left_x = top_center_x - top_length / 2
top_right_x = top_center_x + top_length / 2
top_y = height

# Define the 2D sketch
sketch = (
    cq.Workplane('XY')
    .polyline([
        (bottom_left_x, bottom_y),
        (bottom_right_x, bottom_y),
        (top_right_x, top_y),
        (top_left_x, top_y),
        (bottom_left_x, bottom_y)
    ])
    .close()
)

# Extrude
plate = sketch.extrude(extrude_height)

# Translate to center
plate = plate.translate((final_translate_x, 0, 0))

# Export STL
plate.val().exportStl("ToT.stl")