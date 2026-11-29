import cadquery as cq
square_side = 0.32592
extrude_height = 0.023387
# Define the square base
pts = [
    (0, 0),
    (square_side, 0),
    (square_side, square_side),
    (0, square_side)
]
# Define triangle attached to top edge of square
# The triangle's right angle vertex sits at (0, square_side),
# one leg along top edge to (square_side, square_side),
# the other leg extends vertically by square_side from (0, square_side)
triangle_apex = (0, square_side + square_side)
profile_pts = pts + [triangle_apex, (0, square_side)]
result = (
    cq.Workplane("XY")
    .polyline(profile_pts)
    .close()
    .extrude(extrude_height)
)
result.val().exportStl("MCTS_with_Const.stl")