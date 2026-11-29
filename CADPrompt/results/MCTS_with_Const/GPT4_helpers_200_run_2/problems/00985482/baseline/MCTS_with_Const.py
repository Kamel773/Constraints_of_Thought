import cadquery as cq
# Main trapezoid parameters
length = 0.75
width = 0.340821
height = 0.031444
right_margin = 0.16366
left_margin = 0.117823
# Trapezoidal hole offset
offset = 0.047166
# Calculate Y extents
half_width = width / 2
# Base (bottom) edge X extents
x_left = -length / 2 + left_margin
x_right = length / 2 - right_margin
# Top (upper) edge X extents
x_left_top = -length / 2 + left_margin + (right_margin - left_margin) / width * width
x_right_top = length / 2 - right_margin - (right_margin - left_margin) / width * width
# But since the trapezoid is symmetric in Y, the top and bottom edges are parallel to X, so the base is at y = -half_width, the top is at y = +half_width.
# The left and right X coordinates at bottom and top are:
# Bottom (y = -half_width): x = -length/2 + left_margin (left), x = length/2 - right_margin (right)
# Top (y = +half_width): x = -length/2 + right_margin (left), x = length/2 - left_margin (right)
# Main trapezoid points (counterclockwise)
pts_outer = [
    ( -length/2 + left_margin,   -half_width ), # bottom left
    (  length/2 - right_margin,  -half_width ), # bottom right
    (  length/2 - left_margin,    half_width ), # top right
    ( -length/2 + right_margin,   half_width )  # top left
]
# Inner (hole) trapezoid points, offset inwards by 'offset' on all sides
# At bottom (y = -half_width + offset): left = x + offset, right = x - offset
# At top   (y =  half_width - offset): left = x + offset, right = x - offset
pts_inner = [
    ( -length/2 + left_margin + offset,   -half_width + offset ),
    (  length/2 - right_margin - offset,  -half_width + offset ),
    (  length/2 - left_margin - offset,    half_width - offset ),
    ( -length/2 + right_margin + offset,   half_width - offset )
]
# Make the main trapezoid
result = cq.Workplane("XY").polyline(pts_outer).close().extrude(height)
# Cut the inner trapezoidal hole
result = result.faces("<Z").workplane().polyline(pts_inner).close().cutBlind(-height)
result.val().exportStl("MCTS_with_Const.stl")