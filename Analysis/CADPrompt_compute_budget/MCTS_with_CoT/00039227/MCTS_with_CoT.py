import cadquery as cq
cyl_diameter = 1.27949
cyl_height = 0.4
rect_length = 0.787604
rect_width = 0.506095
cylinder = cq.Workplane('XY').circle(cyl_diameter/2).extrude(cyl_height)
rect_pocket = cq.Workplane('XY').center(0, 0).rect(rect_length, rect_width).extrude(cyl_height * 1.1)
result = cylinder.cut(rect_pocket)
result.val().exportStl('MCTS_with_CoT.stl')