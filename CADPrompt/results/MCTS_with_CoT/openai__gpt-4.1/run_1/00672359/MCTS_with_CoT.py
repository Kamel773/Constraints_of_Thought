import cadquery as cq

# Dimensions
square_side = 0.32592
extrude_height = 0.023387

# Start a new workplane
wp = cq.Workplane("XY")

# Draw the square with its bottom left at (0, 0)
square_pts = [
    (0, 0),
    (square_side, 0),
    (square_side, square_side),
    (0, square_side)
]

# Draw the right triangle attached to the top of the square
# The triangle's right angle is at (0, square_side), legs along X and Y
triangle_pts = [
    (0, square_side),
    (square_side, square_side),
    (0, square_side + square_side)
]

# Combine the points to form the irregular rhombus profile
# Path: start at (0,0) -> (square_side,0) -> (square_side,square_side) -> (0,square_side + square_side) -> (0,square_side) -> (0,0)
profile_pts = [
    (0, 0),
    (square_side, 0),
    (square_side, square_side),
    (0, square_side + square_side),
    (0, square_side),
    (0, 0)
]

result = wp.polyline(profile_pts).close().extrude(extrude_height)

result.val().exportStl("MCTS_with_CoT.stl")