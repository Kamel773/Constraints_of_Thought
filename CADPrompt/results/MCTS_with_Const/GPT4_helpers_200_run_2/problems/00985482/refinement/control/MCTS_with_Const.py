import cadquery as cq
length = 0.75
width = 0.340821
height = 0.031444
right_margin = 0.16366
left_margin = 0.117823
offset = 0.047166
half_width = width / 2
# Outer trapezoid points (counterclockwise)
pts_outer = [
    (-length/2 + left_margin, -half_width),
    (length/2 - right_margin, -half_width),
    (length/2 - left_margin, half_width),
    (-length/2 + right_margin, half_width)
]
# Inner (hole) trapezoid points, offset inwards by 'offset' on all sides
pts_inner = [
    (-length/2 + left_margin + offset, -half_width + offset),
    (length/2 - right_margin - offset, -half_width + offset),
    (length/2 - left_margin - offset, half_width - offset),
    (-length/2 + right_margin + offset, half_width - offset)
]
result = cq.Workplane("XY").polyline(pts_outer).close().extrude(height)
result = result.faces("<Z").workplane().polyline(pts_inner).close().cutBlind(-height)
result.val().exportStl("MCTS_with_Const.stl")
