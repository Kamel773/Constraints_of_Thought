import cadquery as cq

length = 0.21429
width = 0.75
height = 0.21429
hole_dia = 0.05371
edge_pad = 0.048699

# Create the box, centered at the origin
result = cq.Workplane('XY').box(length, width, height)

# Calculate X positions for hole centers
x1 = -length/2 + edge_pad
x2 = length/2 - edge_pad
yc = 0

# Drill two holes through the entire height (Z axis)
result = result.faces('>Z').workplane()
result = result.pushPoints([(x1, yc), (x2, yc)]).hole(hole_dia)

result.val().exportStl('MCTS_with_Const.stl')
