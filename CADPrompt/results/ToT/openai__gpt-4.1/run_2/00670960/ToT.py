import cadquery as cq
import math

# Dimensions
rect_length = 0.75
rect_width = 0.605769
extrude_height = 0.018035

trapezium_base = 0.375  # base of trapezium
trapezium_side = 0.028846  # length of angled sides
base_angle_deg = 45  # degrees
base_angle_rad = math.radians(base_angle_deg)

# Calculate the top length of the isosceles trapezium
# Let the base be at y=0, centered at x=0
# The side forms a 45-deg triangle at each end, so delta_x = side * cos(angle), delta_y = side * sin(angle)
delta_x = trapezium_side * math.cos(base_angle_rad)
delta_y = trapezium_side * math.sin(base_angle_rad)
trapezium_top = trapezium_base - 2 * delta_x

# Positioning: attach base to the bottom (y = -rect_width/2) of the rectangle
# and offset slightly to the right from center
rect_center_x = 0
rect_center_y = 0
trapezium_center_offset_x = 0.07  # small right shift (adjust as needed)

# Trapezium base center position (relative to plate center)
trapezium_base_center_x = rect_center_x + trapezium_center_offset_x
trapezium_base_center_y = rect_center_y - rect_width/2

# Trapezium points (bottom left, bottom right, top right, top left)
bl = (trapezium_base_center_x - trapezium_base/2, trapezium_base_center_y, 0)
br = (trapezium_base_center_x + trapezium_base/2, trapezium_base_center_y, 0)
tl = (bl[0] + delta_x, bl[1] + delta_y, 0)
tr = (br[0] - delta_x, br[1] + delta_y, 0)

# Start modeling
result = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
    .extrude(extrude_height)
)

# Create a trapezium sketch on the same plane
trapezium_wire = (
    cq.Workplane("XY")
    .polyline([bl[:2], br[:2], tr[:2], tl[:2], bl[:2]])
    .close()
)

# Extrude the trapezium and union to plate
trapezium_solid = trapezium_wire.extrude(extrude_height)

result = result.union(trapezium_solid)

# Export
result.val().exportStl("ToT.stl")