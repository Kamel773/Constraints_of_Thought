import cadquery as cq
import math

# Plate dimensions
rect_length = 0.75
rect_width = 0.605769
extrude_height = 0.018035

# Trapezium parameters
trap_base = 0.375  # Attach to rectangle's shorter edge (width)
trap_side = 0.028846  # Length of angled sides
trap_base_angle_deg = 45
trap_base_angle_rad = math.radians(trap_base_angle_deg)

# Compute trapezium top width
# In isosceles trapezium, top_width = base - 2 * side * cos(angle)
trap_top = trap_base - 2 * trap_side * math.cos(trap_base_angle_rad)
# Trapezium height = side * sin(angle)
trap_height = trap_side * math.sin(trap_base_angle_rad)

# Plate center at (0,0); rectangle spans x:[-0.375, 0.375], y:[-0.3028845, 0.3028845]
rect_xmin = -rect_length/2
rect_xmax = rect_length/2
rect_ymin = -rect_width/2
rect_ymax = rect_width/2

# Trapezium base to be attached slightly right of center along top (y=rect_ymax)
# Let's offset the trapezium center by +0.02 units along x
trap_offset_x = 0.02
trap_base_y = rect_ymax  # y position of the base
trap_top_y = trap_base_y + trap_height  # y position of the top

# Compute base and top corners
trap_base_left_x = trap_offset_x - trap_base/2
trap_base_right_x = trap_offset_x + trap_base/2
trap_top_left_x = trap_offset_x - trap_top/2
trap_top_right_x = trap_offset_x + trap_top/2

# Trapezium points (in order)
trap_points = [
    (trap_base_left_x, trap_base_y),
    (trap_base_right_x, trap_base_y),
    (trap_top_right_x, trap_top_y),
    (trap_top_left_x, trap_top_y)
]

# Build plate and trapezium in a single sketch
wp = cq.Workplane("XY")
wp = wp.rect(rect_length, rect_width)
wp = wp.polyline(trap_points).close()
result = wp.extrude(extrude_height)

result.val().exportStl("MCTS_with_CoT.stl")