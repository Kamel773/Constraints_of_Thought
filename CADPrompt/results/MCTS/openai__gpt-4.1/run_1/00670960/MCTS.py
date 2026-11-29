import cadquery as cq
import math

# Dimensions
rect_length = 0.75
rect_width = 0.605769
extrude_height = 0.018035

trapezium_base = 0.375  # base along short edge (width)
trapezium_side = 0.028846  # length of angled sides
trapezium_base_angle_deg = 45
trapezium_base_angle_rad = math.radians(trapezium_base_angle_deg)

# Calculate top width of trapezium
delta_x = trapezium_side * math.cos(trapezium_base_angle_rad)
delta_y = trapezium_side * math.sin(trapezium_base_angle_rad)
top_width = trapezium_base - 2 * delta_x

# Slight right offset of trapezium center from rectangle center
# Let's set an offset of 0.05 units (adjustable as needed)
trapezium_center_offset_x = 0.05

# Rectangle center is at (0, 0)
# Place rectangle with center at (0,0), so edges go from
# x: -rect_length/2 to +rect_length/2
# y: -rect_width/2 to +rect_width/2

# Trapezium base is attached to the top (shorter) edge of the rectangle (y = +rect_width/2)
# Center of trapezium is at (trapezium_center_offset_x, rect_width/2)

# Coordinates of trapezium points:
# Bottom left (BL) and bottom right (BR) along base
bl_x = trapezium_center_offset_x - trapezium_base / 2
br_x = trapezium_center_offset_x + trapezium_base / 2
bl_y = rect_width / 2
br_y = rect_width / 2

# The angled sides go upward from BL and BR by delta_x/delta_y
# Top left (TL) and top right (TR)
tl_x = bl_x + delta_x
tr_x = br_x - delta_x
tl_y = bl_y + delta_y
tr_y = br_y + delta_y

# Start building the model
result = (
    cq.Workplane('XY')
    # Sketch rectangle
    .rect(rect_length, rect_width)
    # Move to start of trapezium
    .moveTo(bl_x, bl_y)
    # Draw isosceles trapezium
    .lineTo(tl_x, tl_y)
    .lineTo(tr_x, tr_y)
    .lineTo(br_x, br_y)
    .close()
    # Extrude composite profile
    .extrude(extrude_height)
)

# Export to STL
result.val().exportStl("MCTS.stl")