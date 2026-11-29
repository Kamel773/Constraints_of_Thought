import cadquery as cq
import math

# Plate parameters
plate_length = 0.75
plate_width = 0.605769
plate_thickness = 0.018035

# Trapezoid parameters
trap_base = 0.375
trap_side = 0.028846
trap_angle_deg = 45
trap_base_y = plate_width / 2
trap_center_x_offset = 0.05
trap_half_base = trap_base / 2
trap_angle_rad = math.radians(trap_angle_deg)
trap_dx = trap_side * math.cos(trap_angle_rad)
trap_dy = trap_side * math.sin(trap_angle_rad)
trap_xc = trap_center_x_offset
base_y = trap_base_y
base_left_x = trap_xc - trap_half_base
base_right_x = trap_xc + trap_half_base
top_left_x = base_left_x + trap_dx
top_right_x = base_right_x - trap_dx
top_y = base_y + trap_dy
trap_pts = [ (base_left_x, base_y), (base_right_x, base_y), (top_right_x, top_y), (top_left_x, top_y) ]

# Create plate
plate = cq.Workplane('XY').rect(plate_length, plate_width).extrude(plate_thickness)

# Create trap as extruded face from the closed wire (removed .constrain(), not a valid method)
trap = cq.Workplane('XY').polyline(trap_pts).close().extrude(plate_thickness)

# Union the two solids
result = plate.union(trap)

# Export to STL
result.val().exportStl('CoV.stl')