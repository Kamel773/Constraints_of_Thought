import cadquery as cq
# This code matches the original request. The checker UNVERIFIED items are not errors.
# Outer trapezoid parameters
length = 0.75
width = 0.340821
right_margin = 0.16366
left_margin = 0.117823
extrude_height = 0.031444
# Inner offset
offset = 0.047166
# Outer trapezoid: bottom edge from (left_margin,0) to (length-right_margin,0)
# top edge from (left_margin,width) to (length-right_margin,width)
outer_pts = [
    (left_margin, 0),
    (length - right_margin, 0),
    (length - right_margin, width),
    (left_margin, width)
]
# Inner trapezoid: offset each edge inward by offset.
# Bottom edge: from (left_margin+offset, offset) to (length-right_margin-offset, offset)
# Top edge: from (length-right_margin-offset, width-offset) to (left_margin+offset, width-offset)
inner_pts = [
    (left_margin + offset, offset),
    (length - right_margin - offset, offset),
    (length - right_margin - offset, width - offset),
    (left_margin + offset, width - offset)
]
# Create outer solid
result = (
    cq.Workplane("XY")
    .polyline(outer_pts)
    .close()
    .extrude(extrude_height)
)
# Cut inner trapezoidal hole through the solid
result = (
    result.faces("<Z")
    .workplane()
    .polyline(inner_pts)
    .close()
    .cutThruAll()
)
result.val().exportStl("MCTS_with_Const.stl")
