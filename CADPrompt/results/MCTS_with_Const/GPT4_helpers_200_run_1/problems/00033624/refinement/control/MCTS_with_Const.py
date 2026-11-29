import cadquery as cq
length = 0.21429
width = 0.75
height = 0.21429
hole_dia = 0.05371
edge_pad = 0.048699
# Create the base rectangle (box)
result = cq.Workplane('XY').box(length, width, height)
# Calculate x-offset for holes (centered in Y)
hole_x_offset = (length / 2) - edge_pad
hole_positions = [(-hole_x_offset, 0), (hole_x_offset, 0)]
# Place holes from the top (+Z) face, all the way through
result = result.faces('+Z').workplane().pushPoints(hole_positions).hole(hole_dia)
# Export to STL
result.val().exportStl('MCTS_with_Const.stl')
