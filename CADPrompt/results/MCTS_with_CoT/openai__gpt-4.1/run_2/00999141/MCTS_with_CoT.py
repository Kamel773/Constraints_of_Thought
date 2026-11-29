import cadquery as cq
import math

# Dimensions
bottom_length = 0.628103
top_length = 0.240157
height = 0.722001
extrude_thickness = 0.011084
top_shift = 0.009237
final_left_shift = 0.018474

# Calculate the bottom edge center
bottom_y = 0.0
top_y = height

# Bottom edge endpoints
bottom_left = (-bottom_length / 2, bottom_y)
bottom_right = (bottom_length / 2, bottom_y)

# Top edge is shifted to the right by top_shift
# So its center is at x = top_shift
top_left = (top_shift - top_length / 2, top_y)
top_right = (top_shift + top_length / 2, top_y)

# Create the trapezium sketch
sketch = (
    cq.Workplane("XY")
    .moveTo(*bottom_left)
    .lineTo(*bottom_right)
    .lineTo(*top_right)
    .lineTo(*top_left)
    .close()
)

# Extrude to thickness
plate = sketch.extrude(extrude_thickness)

# Translate to the left for final centering
final_plate = plate.translate((-final_left_shift, 0, 0))

final_plate.val().exportStl("MCTS_with_CoT.stl")