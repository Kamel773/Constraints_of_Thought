import cadquery as cq
import math

# Plate dimensions
length = 0.75
width = 0.605769
extrude_height = 0.018035

# Trapezium parameters
trap_base = 0.375  # base attached to rectangle's short edge
trap_side = 0.028846  # angular side length
trap_base_angle_deg = 45
trap_base_angle = math.radians(trap_base_angle_deg)

# Calculate trapezium height using law of sines
trap_height = trap_side * math.sin(trap_base_angle)

# The top (shorter) base of the trapezium is:
# Let theta = base angle, b = base, s = side, h = height
# The short base = b - 2 * s * cos(theta)
trap_top = trap_base - 2 * trap_side * math.cos(trap_base_angle)

# Offset of trapezium center to the right (along rectangle's long axis)
# "slightly to the right" - let's use 0.05 units
trap_center_offset = 0.05

# --- Build the sketch ---
# Rectangle: Centered at (0,0), long axis X, short axis Y
rect_cx = 0
rect_cy = 0

# Short edge (width) runs from y = -width/2 to y = +width/2
short_edge_y = -width/2  # Place trapezium at bottom short edge

# Center of trapezium base: x = trap_center_offset, y = short_edge_y
trap_cx = trap_center_offset
trap_cy = short_edge_y

# Trapezium base: from (trap_cx - trap_base/2, short_edge_y) to (trap_cx + trap_base/2, short_edge_y)
base_left = (trap_cx - trap_base/2, short_edge_y)
base_right = (trap_cx + trap_base/2, short_edge_y)

# Left angular point: from base_left, up at 45 deg, length trap_side
left_theta = math.pi/2 + trap_base_angle  # upward, 45 deg left from vertical
left_dx = trap_side * math.cos(math.pi - trap_base_angle)
left_dy = trap_side * math.sin(math.pi - trap_base_angle)
left_point = (base_left[0] + left_dx, base_left[1] + left_dy)

# Right angular point: from base_right, up at 45 deg, length trap_side
right_theta = math.pi/2 - trap_base_angle  # upward, 45 deg right from vertical
right_dx = trap_side * math.cos(trap_base_angle)
right_dy = trap_side * math.sin(trap_base_angle)
right_point = (base_right[0] + right_dx, base_right[1] + right_dy)

# Construct the 2D sketch
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .moveTo(base_left[0], base_left[1])
    .lineTo(base_right[0], base_right[1])
    .lineTo(right_point[0], right_point[1])
    .lineTo(left_point[0], left_point[1])
    .close()
    .extrude(extrude_height)
)

result.val().exportStl("MCTS_with_CoT.stl")