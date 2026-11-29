import cadquery as cq
# Dimensions
length = 1.5
width = 1.2
height = 0.15
large_hole_dia = 0.675
small_hole_dia = 0.1968
edge_offset = 0.033
# Center positions for holes
center_x = 0
center_y = 0
left_hole_x = -length / 2 + edge_offset + small_hole_dia / 2
left_hole_y = 0
right_hole_x = length / 2 - edge_offset - small_hole_dia / 2
right_hole_y = 0
# Create base
result = cq.Workplane('XY').box(length, width, height)
# Cut central large hole
result = result.faces('>Z').workplane().hole(large_hole_dia)
# Cut left small hole
result = result.faces('>Z').workplane().pushPoints([(left_hole_x, left_hole_y)]).hole(small_hole_dia)
# Cut right small hole
result = result.faces('>Z').workplane().pushPoints([(right_hole_x, right_hole_y)]).hole(small_hole_dia)
result.val().exportStl("MCTS_with_CoT.stl")