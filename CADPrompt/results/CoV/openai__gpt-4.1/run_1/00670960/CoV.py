import cadquery as cq
import math

plate_length = 0.75
plate_width = 0.605769
plate_thickness = 0.018035
trap_base = 0.375
trap_side = 0.028846
trap_angle_deg = 45
trap_center_offset_x = 0.05

base_y = plate_width / 2
base_x_left = -trap_base / 2 + trap_center_offset_x
base_x_right = trap_base / 2 + trap_center_offset_x
trap_height = trap_side * math.sin(math.radians(trap_angle_deg))
top_y = base_y + trap_height
dx = trap_side * math.cos(math.radians(trap_angle_deg))
top_x_left = base_x_left + dx
top_x_right = base_x_right - dx

wp = cq.Workplane('XY')
plate_wire = wp.rect(plate_length, plate_width).val()
trap_points = [
    (base_x_left, base_y),
    (base_x_right, base_y),
    (top_x_right, top_y),
    (top_x_left, top_y)
]
trap_wire = wp.polyline(trap_points).close().val()
# The first wire is the outer wire, subsequent wires should be in a LIST as inner wires
face = cq.Face.makeFromWires(plate_wire, [trap_wire])
result = cq.Workplane('XY').add(face).extrude(plate_thickness)
result.val().exportStl('CoV.stl')