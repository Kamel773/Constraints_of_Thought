import cadquery as cq
import math

# Parameters
rect_length = 0.75              # X direction (longer side)
rect_width = 0.605769           # Y direction (shorter side)
extrude_height = 0.018035       # Extrusion thickness

trap_base = 0.375               # Length of trapezium base (attached to rectangle)
trap_side = 0.028846            # Length of each angled side
trap_base_angle_deg = 45        # Base angle, degrees
trap_base_angle = math.radians(trap_base_angle_deg)
trap_shift = 0.05               # Shift to the right of rectangle center (tunable)

# Compute the other base (top) of the trapezium
# Using law of cosines: top = base - 2 * side * cos(angle)
trap_top = trap_base - 2 * trap_side * math.cos(trap_base_angle)
# Height of the trapezium: side * sin(angle)
trap_height = trap_side * math.sin(trap_base_angle)

# Rectangle origin: center of plate at (0,0)
rect_center_x = 0.0
rect_center_y = 0.0

# Y coordinate of bottom edge (shorter side):
rect_bottom_y = -rect_width / 2

# Attach trapezium base to shorter edge, center trapezium slightly to right of rectangle's midpoint
trap_base_center_x = rect_center_x + trap_shift
trap_base_center_y = rect_bottom_y  # base sits on the rectangle's bottom edge

# Calculate vertices of trapezium (2D)
trap_p1_x = trap_base_center_x - trap_base / 2  # left base
trap_p1_y = trap_base_center_y
trap_p2_x = trap_base_center_x + trap_base / 2  # right base
trap_p2_y = trap_base_center_y
trap_p3_x = trap_p2_x - (trap_top / 2)
trap_p3_y = trap_p2_y - trap_height
trap_p4_x = trap_p1_x + (trap_top / 2)
trap_p4_y = trap_p1_y - trap_height

# Create the base rectangle
result = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
)

# Add the trapezium
result = (
    result.polyline([
        (trap_p1_x, trap_p1_y),
        (trap_p2_x, trap_p2_y),
        (trap_p3_x, trap_p3_y),
        (trap_p4_x, trap_p4_y),
        (trap_p1_x, trap_p1_y)
    ])
)

# Close the profile by making a wire
result = result.close()

# Extrude
final = result.extrude(extrude_height)

# Export as STL
final.val().exportStl("MCTS.stl")