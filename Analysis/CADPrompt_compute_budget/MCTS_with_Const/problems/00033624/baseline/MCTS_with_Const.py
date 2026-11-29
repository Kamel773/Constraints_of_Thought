import cadquery as cq
length = 0.21429
width = 0.75
height = 0.21429
hole_dia = 0.05371
edge_pad = 0.048699

# Create the main rectangular solid
result = cq.Workplane('XY').box(length, width, height)

# Calculate hole positions: centered along width, offset from each short end
hole_y = 0
hole_z = 0  # center, holes go through entire height
hole_x1 = -length/2 + edge_pad
hole_x2 = length/2 - edge_pad

# Cut the two holes
result = result.faces('>Z').workplane()
result = result.pushPoints([(hole_x1, hole_y), (hole_x2, hole_y)])
result = result.hole(hole_dia, height)

result.val().exportStl("MCTS_with_Const.stl")