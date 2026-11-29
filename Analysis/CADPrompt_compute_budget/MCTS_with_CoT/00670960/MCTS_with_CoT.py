import cadquery as cq
import math
# Plate dimensions
rect_length = 0.75
rect_width = 0.605769
thickness = 0.018035

# Trapezium parameters
trapezium_base = 0.375
angular_side = 0.028846
base_angle_deg = 45
base_angle_rad = math.radians(base_angle_deg)

# Compute height of the trapezium using the law of sines
# For isosceles trapezium, two angular sides of length angular_side, base of length trapezium_base
# The two equal non-parallel sides (legs) make base_angle with the base at each corner
# We can find the height (h) of the trapezium from the base and angle
# h = angular_side * sin(base_angle)
h_trap = angular_side * math.sin(base_angle_rad)
# Horizontal offset from base to top: dx = angular_side * cos(base_angle)
dx = angular_side * math.cos(base_angle_rad)
# Top side length = base - 2*dx
top_length = trapezium_base - 2 * dx

# Rectangle is centered on XY
rect = cq.Workplane("XY").rect(rect_length, rect_width)

# Positioning the trapezium: attach base to shorter edge (width side), center slightly right of center
# Let's define "slightly to the right" as +0.05 units along X
trapezium_shift_x = 0.05
rect_y = rect_width / 2
base_y = rect_y  # base of trapezium coincides with top edge of rectangle
base_x_center = trapezium_shift_x

# Base left and right points
bl_x = base_x_center - trapezium_base / 2
br_x = base_x_center + trapezium_base / 2
bl_y = base_y
br_y = base_y
# Top left and right points
tl_x = bl_x + dx
tr_x = br_x - dx
tl_y = base_y + h_trap
tr_y = base_y + h_trap

trapezium_pts = [
    (bl_x, bl_y),
    (br_x, br_y),
    (tr_x, tr_y),
    (tl_x, tl_y)
]

result = (
    rect
    .polyline(trapezium_pts)
    .close()
    .extrude(thickness)
)

result.val().exportStl("MCTS_with_CoT.stl")