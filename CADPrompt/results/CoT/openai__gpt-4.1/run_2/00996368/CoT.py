import cadquery as cq
import math

# Dimensions
rect_width = 0.399631
rect_height = 0.091591
semihex_length = (2/3) * rect_width  # 2/3 of rectangle's width
semihex_width = 0.188808
extrude_depth = 0.133054

# Start with the sketch
sketch = cq.Sketch()

# Add centered rectangle (mode should be 'a' for area-based centering)
sketch = sketch.rect(rect_width, rect_height, mode='a')

# Coordinates for the longer edge (bottom edge at y = -rect_height/2)
rect_left_x = -rect_width / 2
rect_right_x = rect_width / 2
rect_bottom_y = -rect_height / 2

# Calculate hex height
hex_height = (math.sqrt(3)/2) * semihex_width

# Semi-hexagon points (counter-clockwise):
p0 = (rect_left_x, rect_bottom_y)
p1 = (rect_left_x + semihex_length, rect_bottom_y)
p2 = (rect_left_x + semihex_length, rect_bottom_y + hex_height/2)
p3 = (rect_left_x, rect_bottom_y + hex_height/2)

# Add the semi-hexagon as a polygon
sketch = sketch.polygon([p0, p1, p2, p3])

# Don't call finalize(). Instead, use the sketch object directly

# Extrude the combined sketch
result = (
    cq.Workplane("XY")
    .placeSketch(sketch)
    .extrude(extrude_depth)
)

# Export as STL
result.val().exportStl("CoT.stl")
