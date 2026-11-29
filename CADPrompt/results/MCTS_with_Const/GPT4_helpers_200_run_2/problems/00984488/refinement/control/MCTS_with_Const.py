import cadquery as cq

square_size = 0.86802
extrude_height = 0.152284
radius = square_size / 2

# Start sketch at the lower-left corner of the square
wp = cq.Workplane('XY')
wp = wp.moveTo(-square_size/2, -square_size/2)
# Draw bottom edge
wp = wp.lineTo(square_size/2, -square_size/2)
# Draw right edge
wp = wp.lineTo(square_size/2, square_size/2)
# Draw semicircle at the top
wp = wp.threePointArc((0, square_size/2 + radius), (-square_size/2, square_size/2))
# Draw left edge back to start
wp = wp.lineTo(-square_size/2, -square_size/2)
# Extrude
result = wp.close().extrude(extrude_height)
result.val().exportStl("MCTS_with_Const.stl")
