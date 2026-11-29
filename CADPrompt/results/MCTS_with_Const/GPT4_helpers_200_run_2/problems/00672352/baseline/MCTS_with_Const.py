import cadquery as cq
length = 0.75
width = 0.375
height = 0.015611
hole_dia = 0.09375
padding = 0.015625
workplane = cq.Workplane('XY')
rect = workplane.rect(length, width).extrude(height)
hole_x = (length / 2) - padding
hole_y = (width / 2) - padding
result = rect.faces('>Z').workplane().pushPoints([(hole_x, hole_y)]).hole(hole_dia)
result.val().exportStl("MCTS_with_Const.stl")