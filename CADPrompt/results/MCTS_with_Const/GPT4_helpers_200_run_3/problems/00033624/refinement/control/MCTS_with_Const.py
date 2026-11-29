import cadquery as cq
length = 0.21429
width = 0.75
height = 0.21429
hole_dia = 0.05371
edge_pad = 0.048699
# Create the base rectangle
rect = cq.Workplane('XY').box(length, width, height)
# Calculate hole positions: centered along Y, offset along X so the center is edge_pad from each end
hole_y = 0
hole_x = (length / 2) - edge_pad
# Place holes on the top face (>Z)
result = rect.faces('>Z').workplane()
result = result.pushPoints([(-hole_x, hole_y), (hole_x, hole_y)]).hole(hole_dia)
result.val().exportStl('MCTS_with_Const.stl')
