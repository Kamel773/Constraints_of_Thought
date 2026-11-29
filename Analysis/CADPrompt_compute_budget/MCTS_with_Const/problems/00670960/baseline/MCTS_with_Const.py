import cadquery as cq
import math
# Plate dimensions
plate_length = 0.75
plate_width = 0.605769
plate_thickness = 0.018035
# Trapezium parameters
trap_base = 0.375
trap_side = 0.028846
trap_angle_deg = 45
trap_angle_rad = math.radians(trap_angle_deg)
# Calculate the top width of the trapezium
trap_top = trap_base - 2 * trap_side * math.cos(trap_angle_rad)
trap_height = trap_side * math.sin(trap_angle_rad)
# Attach trapezium to the right half of the bottom (shorter) edge of the plate
# Let's offset the center of the trapezium to the right by 0.05*plate_length from the center
trap_center_offset_x = 0.05 * plate_length
# Plate center is at (0,0), bottom edge is at y = -plate_width/2
trap_base_y = -plate_width/2
trap_base_x_left = -trap_base/2 + trap_center_offset_x
trap_base_x_right = trap_base/2 + trap_center_offset_x
trap_top_x_left = -trap_top/2 + trap_center_offset_x
trap_top_x_right = trap_top/2 + trap_center_offset_x
trap_top_y = trap_base_y + trap_height
# Define vertices of the trapezium, starting at left base, right base, right top, left top
trap_pts = [
    (trap_base_x_left, trap_base_y),
    (trap_base_x_right, trap_base_y),
    (trap_top_x_right, trap_top_y),
    (trap_top_x_left, trap_top_y)
]
# Build the plate
result = cq.Workplane("XY").rect(plate_length, plate_width).extrude(plate_thickness)
# Add the slim isosceles trapezium as a sketch on the bottom face and extrude it to the same thickness
result = result.faces("<Z").workplane().polyline(trap_pts + [trap_pts[0]]).close().extrude(plate_thickness)
# Export
result.val().exportStl("MCTS_with_Const.stl")