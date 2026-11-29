import cadquery as cq
import math

# Step 1: Define key trapezium dimensions
bottom_length = 0.628103
top_length = 0.240157
height = 0.722001
extrude_thickness = 0.011084
# Horizontal shift of the top edge relative to the center of the bottom edge
center_shift = 0.009237
# Final translation left for centering
final_translate_x = -0.018474

# Step 2: Calculate base angle and side coordinates
# For isosceles trapezium, both non-parallel sides are equal
# The bottom edge is at y=0, top edge at y=height
# Place the bottom edge horizontally at y=0, centered at x=0
x0 = -bottom_length/2
x1 = bottom_length/2

# The center of the top edge is shifted right by center_shift from the bottom edge's center
x2_center = center_shift
x2 = x2_center - top_length/2
x3 = x2_center + top_length/2

y0 = 0  # bottom edge y
y3 = y2 = height  # top edge y

# Vertices are (x0, y0), (x1, y0), (x3, y3), (x2, y2) in order
vertices = [
    (x0, y0),   # left-bottom
    (x1, y0),   # right-bottom
    (x3, y3),   # right-top
    (x2, y2),   # left-top
]

# Step 3: Create the 2D trapezium profile
sketch = (
    cq.Workplane("XY")
    .polyline(vertices)
    .close()
)

# Step 4: Extrude to thickness
plate = sketch.extrude(extrude_thickness)

# Step 5: Translate the plate for final centering
plate = plate.translate((final_translate_x, 0, 0))

# Export as STL
plate.val().exportStl("Const.stl")