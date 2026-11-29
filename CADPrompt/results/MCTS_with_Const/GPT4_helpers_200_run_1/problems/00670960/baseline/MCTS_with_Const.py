import cadquery as cq
import math

# Plate dimensions
plate_length = 0.75
plate_width = 0.605769
thickness = 0.018035

# Trapezium dimensions
trap_base = 0.375
trap_side = 0.028846
trap_base_angle_deg = 45
trap_base_angle_rad = math.radians(trap_base_angle_deg)

# Calculate top width of the isosceles trapezium
dx = trap_side * math.cos(trap_base_angle_rad)
dy = trap_side * math.sin(trap_base_angle_rad)
trap_top = trap_base - 2 * dx

# Trapezium height is dy
trap_height = dy

# Positioning: attach base of trapezium to the shorter edge (Y direction),
# and center it slightly to the right of the rectangle center (let's offset by 0.04 units)
rect_center_x = 0
rect_center_y = 0
trap_offset_x = 0.04
trap_base_center_x = rect_center_x + trap_offset_x
trap_base_center_y = -plate_width / 2

# Compute points for the trapezium
half_base = trap_base / 2
half_top = trap_top / 2

p1 = (trap_base_center_x - half_base, trap_base_center_y)
p2 = (trap_base_center_x + half_base, trap_base_center_y)
p3 = (trap_base_center_x + half_top, trap_base_center_y - trap_height)
p4 = (trap_base_center_x - half_top, trap_base_center_y - trap_height)

# Create plate as a thin box
result = cq.Workplane("XY").box(plate_length, plate_width, thickness, centered=(True, True, False))

# Sketch the trapezium and add it to the plate
trapezium = (
    cq.Workplane("XY")
    .moveTo(*p1)
    .lineTo(*p2)
    .lineTo(*p3)
    .lineTo(*p4)
    .close()
    .extrude(thickness)
)

result = result.union(trapezium)

result.val().exportStl("MCTS_with_Const.stl")