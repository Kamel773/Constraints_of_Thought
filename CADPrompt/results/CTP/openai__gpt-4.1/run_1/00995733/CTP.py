import cadquery as cq

horizontal_length = 0.024896
vertical_length = 0.752339
extrude_depth = 0.018672
curve_dx = 0.015
curve_len = 0.25 * vertical_length
curve_end = (horizontal_length + curve_dx, curve_len)
control = (horizontal_length + curve_dx, curve_len / 2)
straight_len = vertical_length - curve_len
straight_end = (curve_end[0], curve_end[1] + straight_len)

# 'spline' expects a list of points, optionally 'includeCurrent', but not 'controlPoints'.
result = (
    cq.Workplane('XY')
    .moveTo(0, 0)
    .lineTo(horizontal_length, 0)
    .spline([control, curve_end], includeCurrent=True)
    .lineTo(straight_end[0], straight_end[1])
    .lineTo(0, vertical_length)
    .lineTo(0, 0)
    .close()
    .extrude(extrude_depth)
)

result.val().exportStl('CTP.stl')