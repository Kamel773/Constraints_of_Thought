import cadquery as cq
import math

cyl_diameter = 0.02262
cyl_height = 0.75
cyl_radius = cyl_diameter / 2

hole_diameter = 0.015476
hole_radius = hole_diameter / 2

top_hole_offset = 0.06399
top_hole_z = (cyl_height/2) - top_hole_offset
bottom_hole1_offset = 0.004167
bottom_hole1_z = -(cyl_height/2) + bottom_hole1_offset
bottom_hole2_offset = 0.123228
bottom_hole2_z = -(cyl_height/2) + bottom_hole2_offset

hole_radial_pos = cyl_radius - hole_radius - 0.001

hole_angle_1 = 0
hole_angle_2 = 120
hole_angle_3 = 240

x1 = hole_radial_pos * math.cos(math.radians(hole_angle_1))
y1 = hole_radial_pos * math.sin(math.radians(hole_angle_1))
z1 = top_hole_z

x2 = hole_radial_pos * math.cos(math.radians(hole_angle_2))
y2 = hole_radial_pos * math.sin(math.radians(hole_angle_2))
z2 = bottom_hole1_z

x3 = hole_radial_pos * math.cos(math.radians(hole_angle_3))
y3 = hole_radial_pos * math.sin(math.radians(hole_angle_3))
z3 = bottom_hole2_z

result = cq.Workplane("XY").circle(cyl_radius).extrude(cyl_height)

for (x, y, z) in [ (x1, y1, z1), (x2, y2, z2), (x3, y3, z3) ]:
    result = result.transformed(offset=(0,0,z)).workplane(origin=(0,0)).center(x, y).hole(hole_diameter)

result = result.rotate((0,0,0), (1,0,0), 90)

result.val().exportStl("MCTS_with_Const.stl")
