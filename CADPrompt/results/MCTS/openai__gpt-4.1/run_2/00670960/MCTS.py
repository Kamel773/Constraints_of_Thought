import cadquery as cq
import math

# Dimensions
rect_length = 0.75
rect_width = 0.605769
extrude_height = 0.018035

# Trapezium parameters
trap_base = 0.375  # base (to be attached to rectangle's short edge)
trap_side = 0.028846  # length of the angled sides
trap_base_angle_deg = 45  # degrees
trap_base_angle_rad = math.radians(trap_base_angle_deg)

# Rectangle origin at (0,0) on XY
# Place rectangle center at (0,0)

# Calculate base of trapezium center offset (slightly right of center)
# 'Slightly to the right' - we choose e.g. offset by 0.05 units
trap_center_offset = 0.05

# Rectangle corners (centered at origin)
rect_x0 = -rect_length / 2
rect_x1 = rect_length / 2
rect_y0 = -rect_width / 2
rect_y1 = rect_width / 2

# Trapezium base is attached to y = rect_y1 (top of rectangle)
# Center of base is at x = trap_center_offset

# Calculate direction vectors for base and sides
# The base runs from left_base_x to right_base_x at y = rect_y1
trap_base_left_x = trap_center_offset - trap_base / 2
trap_base_right_x = trap_center_offset + trap_base / 2
trap_base_y = rect_y1

# Each angled side is trap_side in length, going up at 45 degrees
# Calculate the height from base to top
trap_height = trap_side * math.sin(trap_base_angle_rad)
trap_top_offset = trap_side * math.cos(trap_base_angle_rad)

# The top of the trapezium is shorter than the base, by 2*trap_top_offset
trap_top_left_x = trap_base_left_x + trap_top_offset
trap_top_right_x = trap_base_right_x - trap_top_offset
trap_top_y = trap_base_y + trap_height

# Points of the trapezium, ordered CCW
trap_pts = [
    (trap_base_left_x, trap_base_y),     # left base
    (trap_base_right_x, trap_base_y),    # right base
    (trap_top_right_x, trap_top_y),      # right top
    (trap_top_left_x, trap_top_y)        # left top
]

# Start 2D sketch
result = (
    cq.Workplane('XY')
    # Draw the rectangle
    .rect(rect_length, rect_width)
    # Draw the trapezium, as a polyline
    .polyline(trap_pts)
    .close()
    # Extrude the combined profile
    .extrude(extrude_height)
)

# Export as STL
result.val().exportStl("MCTS.stl")