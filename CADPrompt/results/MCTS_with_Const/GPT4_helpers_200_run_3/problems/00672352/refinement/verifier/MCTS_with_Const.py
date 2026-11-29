import cadquery as cq
length = 0.75
width = 0.375
height = 0.015611
hole_diameter = 0.09375
padding = 0.015625
grp = cq.Workplane("XY").rect(length, width).extrude(height)
hole_x = (length / 2) - padding
hole_y = (width / 2) - padding
result = grp.faces(">Z").workplane(origin=(0,0,height)).center(hole_x, hole_y).hole(hole_diameter)
result.val().exportStl("MCTS_with_Const.stl")