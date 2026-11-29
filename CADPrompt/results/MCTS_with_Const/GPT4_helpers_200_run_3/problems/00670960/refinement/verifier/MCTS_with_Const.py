import cadquery as cq
import math

rect_length = 0.75
rect_width = 0.605769
extrude_height = 0.018035
trapezium_base = 0.375
trapezium_side = 0.028846
trapezium_angle_deg = 45
delta = 0.01

theta = math.radians(trapezium_angle_deg)
x_offset = trapezium_side * math.cos(theta)
y_offset = trapezium_side * math.sin(theta)
trapezium_top = trapezium_base - 2 * x_offset

rect_cx = 0.0
rect_cy = 0.0
rect_top_y = rect_cy + rect_width/2

t_base_cx = rect_cx + delta
b_left_x = t_base_cx - trapezium_base/2
b_right_x = t_base_cx + trapezium_base/2
b_y = rect_top_y

t_left_x = b_left_x + x_offset
t_right_x = b_right_x - x_offset
t_y = b_y + y_offset

trapezium_pts = [
    (b_left_x, b_y),
    (b_right_x, b_y),
    (t_right_x, t_y),
    (t_left_x, t_y)
]

wp = cq.Workplane("XY")
wp = wp.rect(rect_length, rect_width)
wp = wp.polyline(trapezium_pts).close()
result = wp.extrude(extrude_height)

result.val().exportStl("MCTS_with_Const.stl")
