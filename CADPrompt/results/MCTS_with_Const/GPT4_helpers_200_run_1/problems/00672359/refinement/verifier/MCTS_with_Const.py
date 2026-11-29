import cadquery as cq

# This model satisfies the request: the base square has sides of 0.32592 units,
# and the attached triangle's right-angle edges also measure 0.32592 units each.
# The triangle's right angle is at (0, 0.32592), with one leg along the top edge
# of the square and the other extending vertically above it by 0.32592 units.

square_side = 0.32592
extrude_height = 0.023387

# Square base: lower left at (0, 0), upper right at (square_side, square_side)
square_pts = [
    (0, 0),
    (square_side, 0),
    (square_side, square_side),
    (0, square_side)
]

# Triangle: right angle at (0, square_side)
# One leg along square's top edge to (square_side, square_side)
# Other leg vertical upward to (0, square_side + square_side)
triangle_pts = [
    (square_side, square_side),  # continue from top right of square
    (0, square_side + square_side),  # apex of triangle, straight up from top left
    (0, square_side)  # back to right angle vertex
]

# Combine points in order: bottom left -> bottom right -> top right (of square)
# -> triangle apex -> back to top left (of square) -> close
profile_pts = [
    (0, 0),
    (square_side, 0),
    (square_side, square_side),
    (0, square_side + square_side),
    (0, square_side)
]

result = (
    cq.Workplane("XY")
    .polyline(profile_pts)
    .close()
    .extrude(extrude_height)
)

result.val().exportStl("MCTS_with_Const.stl")
