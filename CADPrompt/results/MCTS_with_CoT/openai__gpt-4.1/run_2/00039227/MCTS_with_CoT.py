import cadquery as cq
cyl_height = 1.0
cyl_diameter = 1.27949
rect_length = 0.787604
rect_width = 0.506095
result = cq.Workplane('XY').circle(cyl_diameter / 2).extrude(cyl_height)
result = result.faces('>Z').workplane().center(0, 0).rect(rect_length, rect_width).cutThruAll()
result.val().exportStl('MCTS_with_CoT.stl')