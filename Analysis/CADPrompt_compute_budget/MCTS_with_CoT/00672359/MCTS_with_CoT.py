import cadquery as cq
square_side = 0.32592
extrude_height = 0.023387
# Start with a workplane on XY
wp = cq.Workplane('XY')
# Draw the square with lower left at (0,0), upper right at (square_side, square_side)
square_pts = [
    (0, 0),
    (square_side, 0),
    (square_side, square_side),
    (0, square_side)
]
# Draw the right triangle attached to the top edge of the square
# Place right angle at (square_side, square_side)
# Triangle points: (0, square_side), (square_side, square_side), (square_side, square_side + square_side)
triangle_pts = [
    (0, square_side),
    (square_side, square_side),
    (square_side, square_side + square_side)
]
# Combine the square and triangle into a single wire
poly_pts = [
    (0, 0),
    (square_side, 0),
    (square_side, square_side),
    (square_side, square_side + square_side),
    (0, square_side),
    (0, 0)
]
result = wp.polyline(poly_pts).close().extrude(extrude_height)
result.val().exportStl("MCTS_with_CoT.stl")