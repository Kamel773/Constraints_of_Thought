import cadquery as cq
square_size = 0.86802
extrude_height = 0.152284
radius = square_size / 2
# Draw square
wp = cq.Workplane('XY').rect(square_size, square_size)
# Draw semicircle on top edge
wp = wp.moveTo(0, square_size / 2).threePointArc((radius, square_size / 2 + radius), (0, square_size / 2 + 2 * radius)).threePointArc((-radius, square_size / 2 + radius), (0, square_size / 2))
# Close profile
profile = wp.close()
result = profile.extrude(extrude_height)
result.val().exportStl("MCTS_with_CoT.stl")