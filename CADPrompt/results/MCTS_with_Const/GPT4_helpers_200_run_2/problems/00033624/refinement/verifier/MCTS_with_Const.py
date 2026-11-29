import cadquery as cq

length = 0.21429
width = 0.21429
height = 0.75
hole_dia = 0.05371
edge_pad = 0.048699

# Build the box, centered at origin (X: length, Y: width, Z: height)
result = cq.Workplane('XY').box(length, width, height)

# Positions for hole centers along X, centered along Y
yc = 0
x1 = -length/2 + edge_pad
x2 =  length/2 - edge_pad

# Drill holes through the Z axis (height)
result = result.faces('>Z').workplane() \
    .pushPoints([(x1, yc), (x2, yc)]) \
    .hole(hole_dia)

# Export
result.val().exportStl('MCTS_with_Const.stl')
