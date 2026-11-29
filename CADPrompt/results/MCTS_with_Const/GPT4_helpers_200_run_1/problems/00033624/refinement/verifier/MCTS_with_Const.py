import cadquery as cq
length = 0.21429
width = 0.75
height = 0.21429
hole_dia = 0.05371
edge_pad = 0.048699
# Create the rectangle (box)
result = cq.Workplane('XY').box(length, width, height)
# Calculate hole positions: holes centered in width, at edge_pad from ends in X
y_pos = 0
x_pos = length / 2 - edge_pad
hole_positions = [(-x_pos, y_pos), (x_pos, y_pos)]
# Place holes from the TOP (+Z), through the part
result = result.faces('>Z').workplane().pushPoints(hole_positions).hole(hole_dia)
result.val().exportStl('MCTS_with_Const.stl')
