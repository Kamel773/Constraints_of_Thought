import cadquery as cq
import math

# Plate dimensions
plate_length = 0.75
plate_width = 0.605769
plate_thickness = 0.018035

# Trapezium dimensions
trap_base = 0.375  # base attached to plate
trap_side = 0.028846  # angular (slant) sides
trap_base_angle_deg = 45
trap_base_angle_rad = math.radians(trap_base_angle_deg)

# Calculate trapezium top length and height
# Consider isosceles trapezium with base (b), side (s), base angle (theta)
# Height = s * sin(theta)
# Offset from base to top along x = s * cos(theta)
trap_height = trap_side * math.sin(trap_base_angle_rad)
trap_offset = trap_side * math.cos(trap_base_angle_rad)
trap_top = trap_base - 2 * trap_offset

# Plate center is at (0,0)
# Attach trapezium base along the top edge (y = +plate_width/2)
# Center of trapezium is offset slightly right of plate center
trap_center_offset = 0.02  # positive x, "slightly right"
trap_base_y = plate_width / 2

# Trapezium points (in XY plane):
# p1: left base point
# p2: right base point
# p3: right top point
# p4: left top point
p1 = (trap_center_offset - trap_base/2, trap_base_y)
p2 = (trap_center_offset + trap_base/2, trap_base_y)
p3 = (trap_center_offset + trap_top/2, trap_base_y + trap_height)
p4 = (trap_center_offset - trap_top/2, trap_base_y + trap_height)

# Start modeling
plate = cq.Workplane("XY").rect(plate_length, plate_width).extrude(plate_thickness)
# Make a 2D sketch of the plate top face
sketch = (cq.Workplane("XY")
    .moveTo(p1[0], p1[1])
    .lineTo(p2[0], p2[1])
    .lineTo(p3[0], p3[1])
    .lineTo(p4[0], p4[1])
    .close())

# Extrude the trapezium by the same thickness
trapezium = sketch.extrude(plate_thickness)

# Combine plate and trapezium
result = plate.union(trapezium)

result.val().exportStl("MCTS_with_Const.stl")
