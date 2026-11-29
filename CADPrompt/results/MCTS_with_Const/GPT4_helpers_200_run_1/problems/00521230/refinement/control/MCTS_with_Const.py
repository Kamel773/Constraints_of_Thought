import cadquery as cq
import math

cyl_diameter = 0.02262
cyl_height = 0.75
cyl_radius = cyl_diameter / 2
hole_diameter = 0.015476
hole_radius = hole_diameter / 2
top_offset = 0.004167
bottom_offset_1 = 0.123228
bottom_offset_2 = 0.06399
top_hole_z = (cyl_height / 2) - top_offset
bottom_hole1_z = -(cyl_height / 2) + bottom_offset_1
bottom_hole2_z = -(cyl_height / 2) + bottom_offset_2
hole_angle_top = 0
hole_angle_bot1 = 120
hole_angle_bot2 = 240
hole_radial_pos = cyl_radius - hole_radius - 0.001
result = cq.Workplane("XY").circle(cyl_radius).extrude(cyl_height)
top_hole_x = hole_radial_pos * math.cos(math.radians(hole_angle_top))
top_hole_y = hole_radial_pos * math.sin(math.radians(hole_angle_top))
result = result.faces(">Z").workplane(origin=(0,0,top_hole_z - cyl_height/2)).center(top_hole_x, top_hole_y).hole(hole_diameter)
bot1_x = hole_radial_pos * math.cos(math.radians(hole_angle_bot1))
bot1_y = hole_radial_pos * math.sin(math.radians(hole_angle_bot1))
result = result.faces("<Z").workplane(origin=(0,0,bottom_hole1_z + cyl_height/2)).center(bot1_x, bot1_y).hole(hole_diameter)
bot2_x = hole_radial_pos * math.cos(math.radians(hole_angle_bot2))
bot2_y = hole_radial_pos * math.sin(math.radians(hole_angle_bot2))
result = result.faces("<Z").workplane(origin=(0,0,bottom_hole2_z + cyl_height/2)).center(bot2_x, bot2_y).hole(hole_diameter)
result = result.rotate((0,0,0), (1,0,0), 90)
result.val().exportStl("MCTS_with_Const.stl")
