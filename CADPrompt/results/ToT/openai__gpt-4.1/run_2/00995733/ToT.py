import cadquery as cq

# Parameters
horizontal_length = 0.024896
vertical_curve_length = 0.752339  # Approx total vertical extent
extrude_depth = 0.018672
horizontal_height = 0.04 * vertical_curve_length  # small height for the 'foot' of the L
vertical_thickness = 0.04 * vertical_curve_length  # thickness of the L

# Starting point
start_x, start_y = 0, 0

# Points for the L shape
# Bottom horizontal 'foot'
horiz_end_x = start_x + horizontal_length
horiz_end_y = start_y

# Vertical section starts at end of horizontal section
# We'll make the vertical section curve slightly to the right
curve_ctrl1 = (horiz_end_x + 0.06 * vertical_curve_length, horiz_end_y + 0.3 * vertical_curve_length)
curve_ctrl2 = (horiz_end_x + 0.09 * vertical_curve_length, horiz_end_y + 0.7 * vertical_curve_length)
curve_end = (horiz_end_x + 0.12 * vertical_curve_length, horiz_end_y + vertical_curve_length)

# Add a straight segment at top
top_end = (curve_end[0], curve_end[1] + 0.04 * vertical_curve_length)

# Right side of vertical section, back down
right_top = (curve_end[0] + vertical_thickness, top_end[1])
right_curve_end = (curve_end[0] + vertical_thickness, curve_end[1])
right_curve_ctrl2 = (curve_ctrl2[0] + vertical_thickness, curve_ctrl2[1])
right_curve_ctrl1 = (curve_ctrl1[0] + vertical_thickness, curve_ctrl1[1])
right_bottom = (horiz_end_x + vertical_thickness, horiz_end_y + horizontal_height)

# Bottom of 'foot', back to start
foot_far = (start_x, start_y + horizontal_height)

# Build the sketch
result = (
    cq.Workplane("XY")
    .moveTo(start_x, start_y)
    .lineTo(horiz_end_x, horiz_end_y)
    .spline([curve_ctrl1, curve_ctrl2, curve_end])
    .lineTo(top_end[0], top_end[1])
    .lineTo(right_top[0], right_top[1])
    .lineTo(right_curve_end[0], right_curve_end[1])
    .spline([right_curve_ctrl2, right_curve_ctrl1, right_bottom], includeCurrent=True)
    .lineTo(foot_far[0], foot_far[1])
    .close()
    .extrude(extrude_depth)
)

# Export as STL
result.val().exportStl("ToT.stl")