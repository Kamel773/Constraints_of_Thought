import cadquery as cq
length = 0.21429
width = 0.75
height = 0.21429
hole_dia = 0.05371
edge_pad = 0.048699
result = cq.Workplane('XY').box(length, width, height)
pass
pass
bb = result.val().BoundingBox()
actual_length = bb.xmax - bb.xmin
actual_width = bb.ymax - bb.ymin
pass
pass
hole_x_offset = length / 2 - edge_pad
hole_positions = [(-hole_x_offset, 0), (hole_x_offset, 0)]
result = result.faces('+Z').workplane().pushPoints(hole_positions).hole(hole_dia)
result.val().exportStl('MCTS_with_Const.stl')
