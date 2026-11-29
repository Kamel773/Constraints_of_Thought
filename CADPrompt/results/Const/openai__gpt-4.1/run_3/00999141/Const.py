import cadquery as cq
import math

# Step 1: Define dimensions
bottom_length = 0.628103
top_length = 0.240157
height = 0.722001
base_angle_deg = 70.0
base_angle_rad = math.radians(base_angle_deg)
extrude_thickness = 0.011084
horizontal_top_shift = 0.009237
final_left_shift = -0.018474  # negative for leftward translation

# Step 2: Calculate coordinates for the 4 vertices of the isosceles trapezium
# Place the bottom edge horizontally at y=0, centered at x=0
# Bottom edge endpoints
x0 = -bottom_length / 2
x1 = bottom_length / 2
y0 = 0.0

# Calculate the horizontal offset from the bottom left point to the top left point
# The slant height is determined by base_angle and height
# For isosceles trapezium, each base angle is at the bottom, so the slant lines go up at base_angle
# The top edge is shorter and will be horizontally centered over the bottom edge, then shifted right
slant_offset = height / math.tan(base_angle_rad)

# Compute the center of the bottom edge
center_bottom_x = 0.0
# The center of the top edge should be shifted by +horizontal_top_shift along x
center_top_x = center_bottom_x + horizontal_top_shift

top_y = height

top_left_x = center_top_x - top_length / 2
top_right_x = center_top_x + top_length / 2

top_left = (top_left_x, top_y)
top_right = (top_right_x, top_y)
bottom_left = (x0, y0)
bottom_right = (x1, y0)

# Step 3: Create the 2D trapezium profile (wire)
trapezium_pts = [
    bottom_left,
    bottom_right,
    top_right,
    top_left,
    bottom_left  # close the wire
]

sketch = (
    cq.Workplane("XY")
    .polyline(trapezium_pts)
    .close()
)

# Step 4: Extrude the sketch
plate = sketch.extrude(extrude_thickness)

# Step 5: Translate the plate leftward
plate = plate.translate((final_left_shift, 0, 0))

# Export STL
plate.val().exportStl("Const.stl")