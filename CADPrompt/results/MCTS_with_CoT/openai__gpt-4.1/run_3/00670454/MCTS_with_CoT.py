import cadquery as cq
# Dimensions
length = 1.125
width = 1.5
height = 0.039474
hole_dia = 0.059211
inset_x = 0.108553
inset_y = 0.098684
# Create base rectangle
result = cq.Workplane('XY').rect(length, width).extrude(height)
# Calculate positions for holes
x_hole = -length/2 + inset_x
# Top hole
y_top = width/2 - inset_y
# Bottom hole
y_bot = -width/2 + inset_y
# Add two holes
result = result.faces('>Z').workplane().pushPoints([(x_hole, y_top), (x_hole, y_bot)]).hole(hole_dia)
# Export
result.val().exportStl("MCTS_with_CoT.stl")