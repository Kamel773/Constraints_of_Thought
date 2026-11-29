import cadquery as cq
import math
plate_length = 0.75
plate_width = 0.605769
thickness = 0.018035
trap_base = 0.375
trap_side = 0.028846
trap_base_angle_deg = 45
trap_base_angle_rad = math.radians(trap_base_angle_deg)
trap_dx = trap_side * math.cos(trap_base_angle_rad)
trap_dy = trap_side * math.sin(trap_base_angle_rad)
trap_top = trap_base - 2 * trap_dx
trap_height = trap_dy
trap_offset_x = 0.04
trap_base_center_x = trap_offset_x
trap_base_center_y = -plate_width / 2
half_base = trap_base / 2
half_top = trap_top / 2
p1 = (trap_base_center_x - half_base, trap_base_center_y)
p2 = (trap_base_center_x + half_base, trap_base_center_y)
p3 = (trap_base_center_x + half_top, trap_base_center_y - trap_height)
p4 = (trap_base_center_x - half_top, trap_base_center_y - trap_height)
result = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(thickness)
    .faces("-Z")
    .workplane()
    .polyline([p1, p2, p3, p4, p1])
    .close()
    .cutBlind(thickness)
)
result.val().exportStl("MCTS_with_Const.stl")