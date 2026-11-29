import cadquery as cq
length = 1.16102
width = 0.0729
height = 1.5
dia = 0.072899
left_hole_x = -length/2 + 0.252909
right_hole_x = length/2 - 0.127776
hole_y = width/2 - 0.595655
result = cq.Workplane('XY').box(length, width, height)
result = result.faces('>Z').workplane().pushPoints([(left_hole_x, hole_y), (right_hole_x, hole_y)]).hole(dia)
result.val().exportStl("MCTS_with_Const.stl")
