import cadquery as cq
import math

# Parameters
rect_length = 0.75
rect_width = 0.605769
extrude_height = 0.018035
trapezium_base = 0.375
trapezium_side = 0.028846
trapezium_angle_deg = 45

delta = 0.01  # shift right of center

# Calculate the top base of the trapezium (isosceles)
theta = math.radians(trapezium_angle_deg)
# The offset in X per side
x_offset = trapezium_side * math.cos(theta)
# The offset in Y per side
y_offset = trapezium_side * math.sin(theta)
# Top width
trapezium_top = trapezium_base - 2 * x_offset

# Rectangle lower left at (-(rect_length/2), -(rect_width/2))
# We'll attach the trapezium to the top edge (y = +rect_width/2)
rect_cx = 0.0
rect_cy = 0.0
rect_top_y = rect_cy + rect_width/2

# Center of trapezium base, shifted slightly right of rectangle center
t_base_cx = rect_cx + delta
# Base endpoints
b_left_x = t_base_cx - trapezium_base/2
b_right_x = t_base_cx + trapezium_base/2
b_y = rect_top_y

# Top endpoints (move up by y_offset, in by x_offset)
t_left_x = b_left_x + x_offset
t_right_x = b_right_x - x_offset
t_y = b_y + y_offset

# Trapezium points (go counterclockwise)
trapezium_pts = [
    (b_left_x, b_y),
    (b_right_x, b_y),
    (t_right_x, t_y),
    (t_left_x, t_y)
]

# Start with rectangle profile
wp = cq.Workplane("XY").rect(rect_length, rect_width)
# Add trapezium profile (wire)
wp = wp.polyline(trapezium_pts).close()
# Extrude the unioned face
result = wp.extrude(extrude_height)

result.val().exportStl("MCTS_with_Const.stl")
