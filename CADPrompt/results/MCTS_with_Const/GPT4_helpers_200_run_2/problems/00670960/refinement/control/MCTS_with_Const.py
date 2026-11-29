import cadquery as cq
import math

plate_length = 0.75
plate_width = 0.605769
plate_thickness = 0.018035
trap_base = 0.375
trap_side = 0.028846
trap_base_angle_deg = 45
trap_base_angle_rad = math.radians(trap_base_angle_deg)
trap_height = trap_side * math.sin(trap_base_angle_rad)
trap_offset = trap_side * math.cos(trap_base_angle_rad)
trap_top = trap_base - 2 * trap_offset
trap_center_offset = 0.02
trap_base_y = plate_width / 2
p1 = (trap_center_offset - trap_base/2, trap_base_y)
p2 = (trap_center_offset + trap_base/2, trap_base_y)
p3 = (trap_center_offset + trap_top/2, trap_base_y + trap_height)
p4 = (trap_center_offset - trap_top/2, trap_base_y + trap_height)
plate = cq.Workplane("XY").rect(plate_length, plate_width).extrude(plate_thickness)
sketch = (
    cq.Workplane("XY")
    .moveTo(p1[0], p1[1])
    .lineTo(p2[0], p2[1])
    .lineTo(p3[0], p3[1])
    .lineTo(p4[0], p4[1])
    .close()
)
trapezium = sketch.extrude(plate_thickness)
result = plate.union(trapezium)
result.val().exportStl("MCTS_with_Const.stl")
