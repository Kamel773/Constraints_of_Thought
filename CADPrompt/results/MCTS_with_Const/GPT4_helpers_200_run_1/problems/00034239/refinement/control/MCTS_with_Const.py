import cadquery as cq
length = 1.5
width = 1.2
height = 0.15
center_hole_dia = 0.675
small_hole_dia = 0.1968
edge_offset = 0.033
wp = cq.Workplane('XY')
result = wp.box(length, width, height)
result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox').hole(center_hole_dia)
hole_y = 0
left_hole_x = -length/2 + edge_offset + small_hole_dia/2
right_hole_x = length/2 - edge_offset - small_hole_dia/2
result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox').pushPoints([(left_hole_x, hole_y), (right_hole_x, hole_y)]).hole(small_hole_dia)
result.val().exportStl("MCTS_with_Const.stl")