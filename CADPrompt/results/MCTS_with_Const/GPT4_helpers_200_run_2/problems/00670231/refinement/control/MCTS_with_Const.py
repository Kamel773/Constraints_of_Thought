import cadquery as cq
length = 0.9
width = 1.5
height = 0.75
hole_dia = 0.45
offset_left = 0.075
result = cq.Workplane('XY').box(length, width, height)
hole_x = -offset_left
hole_y = 0.0
result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox').center(hole_x, hole_y).hole(hole_dia)
result.val().exportStl('MCTS_with_Const.stl')