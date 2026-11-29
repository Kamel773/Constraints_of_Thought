import cadquery as cq
length = 0.9
width = 1.5
height = 0.75
hole_diameter = 0.45
hole_offset = 0.075
result = cq.Workplane('XY').box(length, width, height)
hole_center_x = -hole_offset
hole_center_y = 0
result = result.faces('>Z').workplane().center(hole_center_x, hole_center_y).hole(hole_diameter)
pass
pass
result.val().exportStl('MCTS_with_Const.stl')
