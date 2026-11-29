import cadquery as cq
# Plate dimensions
length = 1.16102
width = 0.0729
height = 1.5
# Hole parameters
dia = 0.072899
# Edge offsets for holes
left_hole_x = -length/2 + 0.252909
right_hole_x = length/2 - 0.127776
hole_y = width/2 - 0.595655  # since width is small, this will be negative (towards bottom)
# Create plate
result = cq.Workplane('XY').box(length, width, height)
# Cut left hole
result = result.faces('>Z').workplane().pushPoints([(left_hole_x, hole_y), (right_hole_x, hole_y)]).hole(dia)
result.val().exportStl("MCTS_with_Const.stl")