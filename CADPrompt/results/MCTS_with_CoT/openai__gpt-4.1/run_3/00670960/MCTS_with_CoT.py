import cadquery as cq
import math

# Rectangle dimensions
rect_length = 0.75
rect_width = 0.605769
extrude_height = 0.018035

# Trapezium parameters
trap_base = 0.375  # base attached to the rectangle
trap_side = 0.028846  # length of each inclined side
trap_base_angle_deg = 45
trap_base_angle_rad = math.radians(trap_base_angle_deg)
# The top (shorter) base can be calculated using the law of cosines
trap_top = trap_base - 2 * trap_side * math.cos(trap_base_angle_rad)
trap_height = trap_side * math.sin(trap_base_angle_rad)

# Positioning
# Attach base of trapezium to the right of the rectangle's short edge center
# Define an offset to the right (e.g., 1/10 of rectangle length)
offset_right = 0.1 * rect_length  # positive X direction

# Rectangle is centered at (0,0)
rect_base_y = -rect_width / 2
trap_base_center_x = offset_right
trap_base_center_y = rect_base_y  # attach to bottom

# Trapezium base endpoints
trap_base_left_x = trap_base_center_x - trap_base / 2
trap_base_right_x = trap_base_center_x + trap_base / 2
trap_base_y = trap_base_center_y

# Trapezium top endpoints
trap_top_left_x = trap_base_left_x + trap_side * math.cos(trap_base_angle_rad)
trap_top_right_x = trap_base_right_x - trap_side * math.cos(trap_base_angle_rad)
trap_top_y = trap_base_y + trap_height

# Rectangle sketch
wp = cq.Workplane("XY")
rect = wp.rect(rect_length, rect_width)

# Trapezium sketch: define 4 points (clockwise)
trap_pts = [
    (trap_base_left_x, trap_base_y),
    (trap_base_right_x, trap_base_y),
    (trap_top_right_x, trap_top_y),
    (trap_top_left_x, trap_top_y)
]

# Add the trapezium to the rectangle sketch
sketch = rect.polyline(trap_pts + [trap_pts[0]])

# Extrude the combined sketch
result = sketch.close().extrude(extrude_height)

# Export to STL
result.val().exportStl("MCTS_with_CoT.stl")