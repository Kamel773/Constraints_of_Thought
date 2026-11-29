import cadquery as cq
import math
cyl_dia = 0.02262
cyl_rad = cyl_dia / 2.0
cyl_height = 0.75
hole_dia = 0.015476
hole_rad = hole_dia / 2.0
top_hole_dist = 0.004167
bottom_hole1_dist = 0.123228
bottom_hole2_dist = 0.06399
hole_offset = cyl_rad - hole_rad - 0.001
angle1 = 0
angle2 = 120
angle3 = 240
def polar_to_cartesian(r, angle_deg):
    theta = math.radians(angle_deg)
    return (r * math.cos(theta), r * math.sin(theta))
result = cq.Workplane("XY").circle(cyl_rad).extrude(cyl_height, both=True)
z_top_hole = (cyl_height / 2.0) - top_hole_dist
z_bottom_hole1 = -(cyl_height / 2.0) + bottom_hole1_dist
z_bottom_hole2 = -(cyl_height / 2.0) + bottom_hole2_dist
x1, y1 = polar_to_cartesian(hole_offset, angle1)
x2, y2 = polar_to_cartesian(hole_offset, angle2)
x3, y3 = polar_to_cartesian(hole_offset, angle3)
result = result.faces(">Z").workplane(origin=(0,0,z_top_hole)).center(x1, y1).hole(hole_dia)
result = result.faces("<Z").workplane(origin=(0,0,z_bottom_hole1)).center(x2, y2).hole(hole_dia)
result = result.faces("<Z").workplane(origin=(0,0,z_bottom_hole2)).center(x3, y3).hole(hole_dia)
result = result.rotate((0,0,0), (0,1,0), 90)
result.val().exportStl("MCTS_with_Const.stl")