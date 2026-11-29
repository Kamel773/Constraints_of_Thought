import cadquery as cq
import math

cyl_dia = 0.375
cyl_rad = cyl_dia / 2
cyl_height = 0.691189
slice_top_len = 0.208765

cylinder = cq.Workplane("XY").circle(cyl_rad).extrude(cyl_height)

x1, y1, z1 = cyl_rad, 0, 0
x2, y2, z2 = cyl_rad - slice_top_len, 0, cyl_height
x3, y3, z3 = -cyl_rad, 0, 0

wedge_length = cyl_dia * 2
wedge_width = cyl_dia * 2
wedge_height = cyl_height * 2

wedge = (
    cq.Workplane("XY")
    .box(wedge_length, wedge_width, wedge_height, centered=(True, True, False))
)

# Calculate the vector from (x1, z1) to (x2, z2) to find the angle
vec_x = x2 - x1
vec_z = z2 - z1
cut_angle_rad = math.atan2(vec_z, vec_x)
cut_angle_deg = math.degrees(cut_angle_rad)

# Move box so its lower face is aligned with z=0, and left edge at x=0
# Then rotate, then translate so the cutting edge coincides with (x1, y1, z1)
wedge = wedge.rotate((0, 0, 0), (0, 1, 0), -cut_angle_deg)
wedge = wedge.translate((x1, 0, 0))

result = cylinder.cut(wedge)
result.val().exportStl("MCTS_with_Const.stl")
