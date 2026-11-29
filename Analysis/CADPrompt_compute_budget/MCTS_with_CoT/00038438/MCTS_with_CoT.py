import cadquery as cq
length = 0.375
width = 0.11438
height = 0.75
p1 = (-length/2, 0)
p2 = (0, width/2)
p3 = (length/2, 0)
p4 = (0, -width/2)
rhombus = cq.Workplane('XY').polyline([p1, p2, p3, p4, p1]).close().extrude(height)
rhombus.val().exportStl("MCTS_with_CoT.stl")