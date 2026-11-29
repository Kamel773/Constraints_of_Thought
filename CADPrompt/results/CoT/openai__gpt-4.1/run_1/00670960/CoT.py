import cadquery as cq
import math

# Plate dimensions
plate_length = 0.75
plate_width = 0.605769
extrude_thickness = 0.018035

# Trapezium dimensions
base_length = 0.375  # base on short edge of rectangle
side_length = 0.028846  # length of the angled sides
base_angle_deg = 45
base_angle_rad = math.radians(base_angle_deg)

# Calculate top length of the trapezium
# For an isosceles trapezium with base b, side s, angle theta:
# The horizontal offset dx = s * cos(theta)
# The vertical offset dy = s * sin(theta)
dx = side_length * math.cos(base_angle_rad)
dy = side_length * math.sin(base_angle_rad)
top_length = base_length - 2*dx

# Placement offset for the trapezium center (slightly to the right of center)
center_offset = 0.05  # shift right by 0.05 units

# Coordinates of the base (attached to bottom short edge)
base_y = -plate_width/2  # bottom of the plate
top_y = base_y + dy  # height of the trapezium
base_x0 = -base_length/2 + center_offset  # left base point
base_x1 = base_length/2 + center_offset   # right base point
top_x0 = base_x0 + dx  # left top point
top_x1 = base_x1 - dx  # right top point

# Start with the main plate
result = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(extrude_thickness)
)

# Make the trapezium as a 2D wire, then extrude and fuse
trapezium_points = [
    (base_x0, base_y),           # left base
    (base_x1, base_y),           # right base
    (top_x1, top_y),             # right top
    (top_x0, top_y),             # left top
]

trapezium = (
    cq.Workplane("XY")
    .polyline(trapezium_points)
    .close()
    .extrude(extrude_thickness)
)

# Fuse the trapezium to the plate
final = result.union(trapezium)

# Export as STL
final.val().exportStl("CoT.stl")
