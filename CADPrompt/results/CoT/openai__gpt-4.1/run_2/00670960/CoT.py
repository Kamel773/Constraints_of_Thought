import cadquery as cq
import math

# Plate dimensions
plate_length = 0.75
plate_width = 0.605769
extrude_height = 0.018035

# Trapezium parameters
trapezium_base = 0.375  # base attached to plate (along width)
trapezium_side = 0.028846  # length of angled sides
trapezium_base_angle_deg = 45  # degrees
trapezium_base_angle_rad = math.radians(trapezium_base_angle_deg)

# Calculate the top length of the trapezium
# The height of the trapezium from angled side and base angle
trapezium_height = trapezium_side * math.sin(trapezium_base_angle_rad)
delta_x = trapezium_side * math.cos(trapezium_base_angle_rad)
trapezium_top = trapezium_base - 2 * delta_x

# Positioning: center the plate at (0,0)
# The base of the trapezium will be attached to the top (shorter) edge of the plate (along width)
# Shift the trapezium's center slightly to the right of the plate's center on X (say, by 0.05 units)
trapezium_offset_x = 0.05
plate_center_x = 0.0
plate_center_y = 0.0

# Plate's shorter edge is along Y (width direction)
plate_top_y = plate_width / 2

# Trapezium base center
trap_center_x = plate_center_x + trapezium_offset_x
trap_base_y = plate_top_y  # Attach to top edge of plate
trap_top_y = trap_base_y + trapezium_height

# Calculate vertices of the trapezium
trap_base_left = (trap_center_x - trapezium_base / 2, trap_base_y)
trap_base_right = (trap_center_x + trapezium_base / 2, trap_base_y)
trap_top_left = (trap_center_x - trapezium_top / 2, trap_top_y)
trap_top_right = (trap_center_x + trapezium_top / 2, trap_top_y)

# Start building
result = (
    cq.Workplane("XY")
    .center(plate_center_x, plate_center_y)
    .rect(plate_length, plate_width)
    .extrude(extrude_height)
)

# Create the trapezium as a wire, then extrude and fuse
trapezium = (
    cq.Workplane("XY")
    .moveTo(*trap_base_left)
    .lineTo(*trap_top_left)
    .lineTo(*trap_top_right)
    .lineTo(*trap_base_right)
    .close()
    .extrude(extrude_height)
)

# Combine both shapes
final = result.union(trapezium)

# Export to STL
final.val().exportStl("CoT.stl")
