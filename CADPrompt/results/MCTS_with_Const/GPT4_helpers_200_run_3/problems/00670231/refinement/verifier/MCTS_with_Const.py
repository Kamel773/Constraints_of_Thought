import cadquery as cq
length = 0.9
width = 1.5
height = 0.75
hole_diameter = 0.45
hole_offset = 0.075
result = cq.Workplane('XY').box(length, width, height)
hole_center_x = -hole_offset
result = result.faces('>Z').workplane(origin=(0,0,height/2)).center(hole_center_x, 0).hole(hole_diameter, height + 0.01)
result.val().exportStl('MCTS_with_Const.stl')