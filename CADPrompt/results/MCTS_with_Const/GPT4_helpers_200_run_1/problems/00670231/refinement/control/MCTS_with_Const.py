import cadquery as cq
length = 0.9
width = 1.5
height = 0.75
hole_diameter = 0.45
offset_left = 0.075
result = cq.Workplane("XY").box(length, width, height)
hole_center_x = -offset_left
hole_center_y = 0
hole_center_z = 0
result = result.workplane(offset=height/2).center(hole_center_x, hole_center_y).hole(hole_diameter)
result.val().exportStl("MCTS_with_Const.stl")