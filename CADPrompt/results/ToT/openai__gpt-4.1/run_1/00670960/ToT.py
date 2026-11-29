import cadquery as cq
import math

# Plate dimensions
plate_length = 0.75
plate_width = 0.605769
extrude_height = 0.018035

# Trapezium parameters
trap_base = 0.375
trap_side = 0.028846
trap_angle_deg = 45
trap_angle_rad = math.radians(trap_angle_deg)

# Calculate the top width of the trapezium
trap_top = trap_base - 2 * trap_side * math.cos(trap_angle_rad)
trap_height = trap_side * math.sin(trap_angle_rad)

# Positioning: center of trapezium is slightly right of plate center on the short edge
delta_x = 0.05  # shift right by 0.05 units (adjust as needed)

# Start with the plate
result = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(extrude_height)
)

# Plate origin is at (0, 0), plate runs from
# x: -plate_length/2 to +plate_length/2
# y: -plate_width/2 to +plate_width/2
# We'll attach the trapezium to the top (y = +plate_width/2)

# Trapezium base center
base_center_x = delta_x
base_center_y = plate_width / 2

# Calculate trapezium points (in XY)
# Base points
p1 = (base_center_x - trap_base/2, base_center_y)
p2 = (base_center_x + trap_base/2, base_center_y)
# Top points (move up by trap_height, and in by the difference in width/2)
shift = (trap_base - trap_top) / 2
p3 = (base_center_x + trap_top/2, base_center_y + trap_height)
p4 = (base_center_x - trap_top/2, base_center_y + trap_height)

# Make the trapezium as a wire and extrude
trapezium = (
    cq.Workplane("XY")
    .polyline([p1, p2, p3, p4, p1])
    .close()
    .extrude(extrude_height)
)

# Combine plate and trapezium
final = result.union(trapezium)

# Export
final.val().exportStl("ToT.stl")