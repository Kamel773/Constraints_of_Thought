import cadquery as cq
cyl_diameter = 0.95
cyl_height = 0.475
rect_width = 0.76
rect_length = 0.7
rect_height = 0.0275
rect_extrude = 0.2375
result = cq.Workplane('XY').circle(cyl_diameter / 2).extrude(cyl_height)
result = result.workplane(offset=cyl_height).rect(rect_width, rect_length).extrude(rect_extrude)
result.val().exportStl("MCTS_with_Const.stl")