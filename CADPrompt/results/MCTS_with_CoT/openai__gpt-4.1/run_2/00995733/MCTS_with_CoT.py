import cadquery as cq
from math import sin, cos, pi

depth = 0.018672
horizontal_len = 0.024896
spline_len = 0.752339
spline_height = 0.65
spline_offset = 0.012
vertical_len = 0.08
thickness = 0.004

# Key points
p0 = (0, 0)
p1 = (horizontal_len, 0)
p2 = (horizontal_len + spline_offset, spline_height * 0.4)
p3 = (horizontal_len + spline_offset, spline_height)
p4 = (horizontal_len + spline_offset, spline_height + vertical_len)
p5 = (horizontal_len + spline_offset - thickness, spline_height + vertical_len)
p6 = (horizontal_len + spline_offset - thickness, spline_height)
p7 = (horizontal_len - thickness, spline_height * 0.4)
p8 = (horizontal_len - thickness, 0)

# The problem is that the spline segments are not connected at the endpoints,
# which leads to a disconnected wire error.
# Instead, construct the wire as a continuous path specifying all spline points in one go where needed.

sk = (
    cq.Workplane('XY')
    .moveTo(*p0)
    .lineTo(*p1)
    .spline([p2, p3, p4, p5, p6, p7, p8])
    .lineTo(*p0)
    .close()
)

result = sk.extrude(depth)
result.val().exportStl("MCTS_with_CoT.stl")