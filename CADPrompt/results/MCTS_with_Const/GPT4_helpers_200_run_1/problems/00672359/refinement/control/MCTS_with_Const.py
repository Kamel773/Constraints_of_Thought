import cadquery as cq
square_side = 0.32592
extrude_height = 0.023387
# Square corners
square_pts = [
    (0, 0),
    (square_side, 0),
    (square_side, square_side),
    (0, square_side)
]
# Triangle attached to the top edge of the square
# Right angle at (square_side, square_side), legs along +x and +y
triangle_pts = [
    (square_side, square_side),
    (square_side + square_side, square_side),
    (square_side, square_side + square_side)
]
# Combine points: square (no repeat of (0, square_side)), then triangle (no repeat of (square_side, square_side))
profile_pts = square_pts + triangle_pts[1:] + [square_pts[0]]
result = (
    cq.Workplane("XY")
    .polyline(profile_pts)
    .close()
    .extrude(extrude_height)
)
result.val().exportStl("MCTS_with_Const.stl")
