import cadquery as cq

# Dimensions
rect_length = 0.051687  # Shorter edge (X)
rect_width = 0.120604   # Longer edge (Y)
trapezium_base = rect_length
trapezium_top = 0.02  # Arbitrary top length, must be less than base to form isosceles trapezium
trapezium_height = 0.03  # Arbitrary height for the trapezium
extrude_height = 0.75

# Draw the rectangle starting at (0, 0)
wp = cq.Workplane("XY")
rect = wp.moveTo(0, 0).rect(rect_length, rect_width, centered=False)

# Coordinates of the rectangle's top edge (shorter side):
# The base of the trapezium will align with y = rect_width
base_left = (0, rect_width)
base_right = (rect_length, rect_width)
# The top of the trapezium will be shifted inward by (base - top)/2 on both sides
x_offset = (trapezium_base - trapezium_top) / 2
trapezium_top_left = (x_offset, rect_width + trapezium_height)
trapezium_top_right = (rect_length - x_offset, rect_width + trapezium_height)

# Draw the trapezium by adding lines to the sketch
sketch = (
    wp.moveTo(0, 0)  # Bottom left
    .lineTo(rect_length, 0)  # Bottom right
    .lineTo(rect_length, rect_width)  # Top right of rectangle, base right of trapezium
    .lineTo(trapezium_top_right[0], trapezium_top_right[1])  # Trapezium top right
    .lineTo(trapezium_top_left[0], trapezium_top_left[1])  # Trapezium top left
    .lineTo(0, rect_width)  # Base left of trapezium, top left of rectangle
    .close()
)

result = sketch.extrude(extrude_height)
result.val().exportStl("MCTS_with_CoT.stl")