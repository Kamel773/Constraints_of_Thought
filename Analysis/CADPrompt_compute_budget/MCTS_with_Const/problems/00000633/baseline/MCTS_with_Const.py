import cadquery as cq
length = 0.75
width = 0.1875
height = 0.00391
hole_dia = 0.12512
# Create the solid rectangular block
result = cq.Workplane('XY').box(length, width, height)
# Cut a circular hole through the center
result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox').hole(hole_dia)
# Export the result as STL
result.val().exportStl('MCTS_with_Const.stl')