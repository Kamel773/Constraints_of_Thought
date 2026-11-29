import cadquery as cq
import math

# Plate dimensions
length = 0.75
width = 0.605769
thickness = 0.018035

# Trapezium parameters
trapezium_base = 0.375  # base attached to rectangle
trapezium_side = 0.028846  # length of slant sides
base_angle_deg = 45
base_angle_rad = math.radians(base_angle_deg)

# Calculate top width of trapezium
# For isosceles trapezium: top width = base - 2 * (side * cos(angle))
trapezium_top = trapezium_base - 2 * (trapezium_side * math.cos(base_angle_rad))
trapezium_height = trapezium_side * math.sin(base_angle_rad)

# Offset to place the trapezium slightly to the right of center (e.g., by 0.02 units)
trapezium_offset = 0.02

# Create base plate
plate = cq.Workplane("XY").rect(length, width)

# Shorter edge is along the Y-axis, so place trapezium on top edge (Y = width/2)
# Center of plate is at (0,0), so top edge center is (0, width/2)
# Shift trapezium center by trapezium_offset to the right (positive X)
trapezium_cx = trapezium_offset
trapezium_cy = width / 2

# Vertices of trapezium (from left to right, attached to top edge)
# Base vertices (attached to rectangle):
base_left_x = trapezium_cx - trapezium_base / 2
base_left_y = trapezium_cy
base_right_x = trapezium_cx + trapezium_base / 2
base_right_y = trapezium_cy
# Top vertices (further from plate):
top_left_x = base_left_x + trapezium_side * math.sin(base_angle_rad)
top_left_y = base_left_y + trapezium_height

top_right_x = base_right_x - trapezium_side * math.sin(base_angle_rad)
top_right_y = base_right_y + trapezium_height

# Draw the trapezium as a wire
trapezium_pts = [
    (base_left_x, base_left_y),
    (base_right_x, base_right_y),
    (top_right_x, top_right_y),
    (top_left_x, top_left_y)
]

# Add trapezium to plate
sketch = (
    plate
    .workplane(offset=0)
    .polyline(trapezium_pts)
    .close()
)

# Extrude the shape
result = sketch.extrude(thickness)

# Export to STL
result.val().exportStl("CoT.stl")