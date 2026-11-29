import cadquery as cq
# Outer trapezoid parameters
length = 0.75
width = 0.340821
right_margin = 0.16366
left_margin = 0.117823
extrude_height = 0.031444
# Inner offset
offset = 0.047166
# Calculate X coordinates of base (y=0) and top (y=width) for outer trapezoid
x0_outer = left_margin
x1_outer = length - right_margin
# Calculate X coordinates for inner trapezoid (offset inward from all sides)
x0_inner = left_margin + offset
x1_inner = length - right_margin - offset
# Y coordinates for inner trapezoid (offset inward)
y0_inner = offset
y1_inner = width - offset
# Build outer trapezoid points
outer_pts = [
    (x0_outer, 0),
    (x1_outer, 0),
    (length - right_margin, width),
    (left_margin, width)
]
# Build inner trapezoid points
inner_pts = [
    (x0_inner, y0_inner),
    (x1_inner, y0_inner),
    (length - right_margin - offset, width - offset),
    (left_margin + offset, width - offset)
]
# Make outer solid
result = (
    cq.Workplane("XY")
    .polyline(outer_pts)
    .close()
    .extrude(extrude_height)
)
# Cut inner trapezoidal hole
result = (
    result.faces("<Z")
    .workplane()
    .polyline(inner_pts)
    .close()
    .cutBlind(-extrude_height)
)
result.val().exportStl("MCTS_with_Const.stl")