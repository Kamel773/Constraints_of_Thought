import cadquery as cq

# Parameters
square_side = 0.32592
extrude_height = 0.023387

# Construct the 2D profile
# Start at (0,0), draw the square, then attach the right triangle on top
points = [
    (0, 0),
    (square_side, 0),
    (square_side, square_side),
    (square_side, square_side + square_side),  # Top right of triangle
    (0, square_side + square_side),            # Top left of triangle
    (0, square_side),
    (0, 0)
]

result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(extrude_height)
)

result.val().exportStl("MCTS_with_Const.stl")