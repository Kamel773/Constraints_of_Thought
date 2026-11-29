import cadquery as cq
length = 0.75
width = 0.340821
right_margin = 0.16366
left_margin = 0.117823
extrude_height = 0.031444
offset = 0.047166
x0_outer = left_margin
x1_outer = length - right_margin
y0_outer = 0
y1_outer = width
outer_pts = [
    (x0_outer, y0_outer),
    (x1_outer, y0_outer),
    (length - right_margin, width),
    (left_margin, width)
]
x0_inner = left_margin + offset
x1_inner = length - right_margin - offset
y0_inner = offset
y1_inner = width - offset
inner_pts = [
    (x0_inner, y0_inner),
    (x1_inner, y0_inner),
    (length - right_margin - offset, width - offset),
    (left_margin + offset, width - offset)
]
result = (
    cq.Workplane("XY")
    .polyline(outer_pts)
    .close()
    .extrude(extrude_height)
)
result = (
    result.faces("<Z")
    .workplane()
    .polyline(inner_pts)
    .close()
    .cutBlind(-extrude_height)
)
result.val().exportStl("MCTS_with_Const.stl")
