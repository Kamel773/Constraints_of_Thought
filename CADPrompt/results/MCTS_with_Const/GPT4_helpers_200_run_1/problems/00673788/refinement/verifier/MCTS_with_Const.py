import cadquery as cq

# Dimensions
square_size = 1.5
extrude_height = 0.09375
triangle_base = 1.125  # along bottom edge (x direction)
triangle_height = 1.3125  # along right edge (y direction)

# Create the base square and extrude
result = cq.Workplane("XY").rect(square_size, square_size).extrude(extrude_height)

# Triangle vertices (XY plane)
# Square corners:
# (0,0) = bottom-left
# (square_size,0) = bottom-right
# (square_size,square_size) = top-right
# (0,square_size) = top-left
triangle_pts = [
    (square_size, 0),  # bottom-right (right angle)
    (square_size - triangle_base, 0),  # left along bottom edge
    (square_size, triangle_height)  # up along right edge
]

# Cut the triangle from the bottom-right corner
triangle_cut = (
    cq.Workplane("XY")
        .polyline(triangle_pts)
        .close()
        .extrude(extrude_height + 0.01)  # ensure through-cut
)

result = result.cut(triangle_cut)

result.val().exportStl("MCTS_with_Const.stl")
