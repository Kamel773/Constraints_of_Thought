import cadquery as cq
length = 1.5
width = 1.2
height = 0.15
large_hole_dia = 0.675
small_hole_dia = 0.1968
edge_offset = 0.033
result = cq.Workplane('XY').box(length, width, height)
result = result.faces('>Z').workplane(centerOption='CenterOfMass').hole(large_hole_dia)
y_center = 0
left_x = -length/2 + edge_offset
right_x = length/2 - edge_offset
result = result.faces('>Z').workplane(centerOption='CenterOfMass').pushPoints([(left_x, y_center), (right_x, y_center)]).hole(small_hole_dia)
result.val().exportStl("MCTS_with_Const.stl")