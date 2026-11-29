import cadquery as cq

square_size = 0.86802
extrude_height = 0.152284
radius = square_size / 2

# Draw the square
wp = cq.Workplane('XY').rect(square_size, square_size)

# Attach the semicircle to the top edge
# The center of the semi-circle is at (0, square_size/2)
wp = wp.moveTo(0, square_size/2).threePointArc((radius, square_size/2), (0, square_size/2 + radius)).threePointArc((-radius, square_size/2), (0, square_size/2))

# Close the shape (the .rect and .moveTo/.threePointArc create a closed profile)
result = wp.close().extrude(extrude_height)

result.val().exportStl("MCTS_with_Const.stl")