import cadquery as cq

square_size = 0.86802
extrude_height = 0.152284
radius = square_size / 2

# Start a 2D workplane
wp = cq.Workplane('XY')

# Draw the square by moving to the bottom-left, then using a polyline to define the square
square = (
    wp.moveTo(-square_size/2, -square_size/2)
      .lineTo(square_size/2, -square_size/2)
      .lineTo(square_size/2, square_size/2)
      .lineTo(-square_size/2, square_size/2)
      .close()
)

# Draw the semicircle attached to the top edge
# Start at the right top corner
semicircle = (
    square.moveTo(square_size/2, square_size/2)
    .threePointArc((0, square_size/2 + radius), (-square_size/2, square_size/2))
    .close()
)

# Extrude the combined shape
result = semicircle.extrude(extrude_height)

result.val().exportStl("MCTS_with_Const.stl")
