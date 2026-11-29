# CADQuery code for the described object
import cadquery as cq
import math

# Dimensions (in units)
rect_length = 0.75
rect_width = 0.605769  # shorter side
extrude_height = 0.018035

# Trapezium dimensions
trapezium_base = 0.375  # attached to rectangle's short edge
side_length = 0.028846
base_angle_deg = 45
base_angle_rad = math.radians(base_angle_deg)

# Calculate top width of trapezium
delta_x = side_length * math.cos(base_angle_rad)
delta_y = side_length * math.sin(base_angle_rad)
trapezium_top = trapezium_base - 2 * delta_x
trapezium_height = delta_y

# Positioning: center of trapezium base is offset to the right of rectangle center
# Let's offset by 0.05 units to the right (positive X direction)
trapezium_offset_x = 0.05

# Rectangle bottom left corner at (0,0)
# Place rectangle at origin
plate = cq.Workplane('XY').box(rect_length, rect_width, extrude_height, centered=(True, True, False))

# Rectangle bottom edge center (shorter side at Y = -rect_width/2)
rect_edge_y = -rect_width/2
rect_edge_x = 0

# Trapezium base center
trap_base_cx = rect_edge_x + trapezium_offset_x
trap_base_cy = rect_edge_y

# Trapezium base endpoints
trap_base_left_x = trap_base_cx - trapezium_base/2
trap_base_left_y = trap_base_cy
trap_base_right_x = trap_base_cx + trapezium_base/2
trap_base_right_y = trap_base_cy

# Trapezium top endpoints
trap_top_left_x = trap_base_left_x + delta_x
trap_top_left_y = trap_base_left_y + delta_y
trap_top_right_x = trap_base_right_x - delta_x
trap_top_right_y = trap_base_right_y + delta_y

# Build the trapezium as a wire
trapezium_pts = [
    (trap_base_left_x, trap_base_left_y),
    (trap_base_right_x, trap_base_right_y),
    (trap_top_right_x, trap_top_right_y),
    (trap_top_left_x, trap_top_left_y)
]

# Extrude the trapezium to the same height as the plate
trapezium = (
    cq.Workplane('XY')
    .polyline(trapezium_pts)
    .close()
    .extrude(extrude_height)
)

# Combine the plate and the trapezium
result = plate.union(trapezium)

# Export as STL
result.val().exportStl("ToT.stl")