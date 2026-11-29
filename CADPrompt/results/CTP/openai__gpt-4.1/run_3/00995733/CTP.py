import cadquery as cq

horizontal_length = 0.024896
vertical_spline_length = 0.752339
vertical_straight_length = 0.04
extrude_depth = 0.018672
thickness = 0.025

# Define control points for splines
ctrl_pts = [
    (horizontal_length, 0.15),
    (horizontal_length-0.004, 0.4),
    (horizontal_length-0.014, 0.6),
    (horizontal_length-0.024896, vertical_spline_length)
]
inner_ctrl_pts = [
    (horizontal_length-thickness, 0.15),
    (horizontal_length-thickness-0.004, 0.4),
    (horizontal_length-thickness-0.014, 0.6),
    (horizontal_length-thickness-0.024896, vertical_spline_length)
]

# Start profile
wp = cq.Workplane('XY')
wp = wp.moveTo(0, 0)
wp = wp.lineTo(horizontal_length, 0)
wp = wp.lineTo(ctrl_pts[0][0], ctrl_pts[0][1])  # Move to the spline start point
wp = wp.spline(ctrl_pts)  # Add outer spline
wp = wp.lineTo(horizontal_length-0.024896, vertical_spline_length + vertical_straight_length)  # Top outer
wp = wp.lineTo(horizontal_length-0.024896-thickness, vertical_spline_length + vertical_straight_length)  # Top inner
wp = wp.lineTo(inner_ctrl_pts[0][0], inner_ctrl_pts[0][1])  # Inner spline start
wp = wp.spline(inner_ctrl_pts[::-1])  # Add inner spline, reversed
wp = wp.lineTo(0, 0.15)  # Down to left vertical start
wp = wp.close()  # Close the wire explicitly

result = wp.extrude(extrude_depth)
result.val().exportStl('CTP.stl')