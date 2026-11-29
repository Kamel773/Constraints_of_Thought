import cadquery as cq
length = 0.21429
width = 0.75
height = 0.21429
hole_dia = 0.05371
edge_pad = 0.048699
rect = cq.Workplane('XY').box(length, width, height)
hole_y = 0  # centered along width
offset_x = (length / 2) - edge_pad
result = rect.faces('>Z').workplane()
result = result.pushPoints([(-offset_x, hole_y), (offset_x, hole_y)]).hole(hole_dia)
result.val().exportStl('MCTS_with_Const.stl')