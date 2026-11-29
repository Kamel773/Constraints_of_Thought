import cadquery as cq
import math

# Plate dimensions
plate_length = 0.75
plate_width = 0.605769
plate_thickness = 0.018035

# Trapezium parameters
trapezium_base = 0.375
trapezium_side = 0.028846
trapezium_angle_deg = 45
trapezium_angle_rad = math.radians(trapezium_angle_deg)

# Calculate the length of the top side of the trapezium
# For isosceles trapezium and given base + two equal sides + their angles
# The vertical height of the side triangle:
trapezium_height = trapezium_side * math.sin(trapezium_angle_rad)
# Horizontal offset from base to top
side_offset = trapezium_side * math.cos(trapezium_angle_rad)
# Top length
trapezium_top = trapezium_base - 2 * side_offset

# Y position of the shorter edge (bottom of rectangle)
plate_bottom_y = -plate_width / 2

# Slight right offset for trapezium center (e.g. 0.05 units to the right)
trapezium_offset_x = 0.05

# Center of the base of the trapezium (on the rectangle's bottom edge)
trapezium_center_x = trapezium_offset_x
trapezium_base_y = plate_bottom_y

# Trapezium base endpoints
base_left = (trapezium_center_x - trapezium_base / 2, trapezium_base_y)
base_right = (trapezium_center_x + trapezium_base / 2, trapezium_base_y)

# Trapezium top endpoints (height above base)
top_left = (base_left[0] + side_offset, base_left[1] + trapezium_height)
top_right = (base_right[0] - side_offset, base_right[1] + trapezium_height)

# Begin modeling
result = (
    cq.Workplane("XY")
    # Draw the rectangle plate
    .rect(plate_length, plate_width)
    .extrude(plate_thickness)
)

# Now sketch the trapezium on the bottom face of the plate
trapezium_points = [
    base_left,
    base_right,
    top_right,
    top_left
]

# Add the trapezium as a thin feature attached to the bottom edge
result = (
    result.faces("<Z").workplane(centerOption='CenterOfMass')
    .polyline(trapezium_points)
    .close()
    .extrude(plate_thickness)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")