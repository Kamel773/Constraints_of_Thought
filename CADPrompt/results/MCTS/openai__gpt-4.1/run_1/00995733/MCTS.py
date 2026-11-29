import cadquery as cq

# Parameters
horizontal_length = 0.024896
vertical_curve_length = 0.752339
extrude_depth = 0.018672
thickness = 0.008  # Reasonable thickness for 2D profile

# Start at (0,0)
start = (0, 0)
# End of horizontal section
horiz_end = (horizontal_length, 0)
# Spline control points (gentle upward curve)
spline_cp1 = (horizontal_length + 0.02, 0.08)
spline_cp2 = (horizontal_length + 0.012, vertical_curve_length * 0.6)
spline_end = (horizontal_length, vertical_curve_length)
# End of vertical straight portion
vert_end = (horizontal_length, vertical_curve_length + 0.08)

# Top inner vertical end
inner_vert_end = (horizontal_length - thickness, vertical_curve_length + 0.08)
# Inner spline end
inner_spline_end = (horizontal_length - thickness, vertical_curve_length)
# Inner spline control points
inner_spline_cp2 = (horizontal_length - thickness - 0.012, vertical_curve_length * 0.6)
inner_spline_cp1 = (horizontal_length - thickness - 0.02, 0.08)
# Bottom inner horizontal point
inner_horiz_end = (horizontal_length - thickness, 0)

# Build the profile
result = (
    cq.Workplane("XY")
    .moveTo(*start)
    .lineTo(*horiz_end)
    .spline([spline_cp1, spline_cp2, spline_end])
    .lineTo(*vert_end)
    .lineTo(*inner_vert_end)
    .lineTo(*inner_spline_end)
    # REVERSE the order of inner spline control points to match the flow of the wire
    .spline([inner_spline_end, inner_spline_cp2, inner_spline_cp1, inner_horiz_end])
    .close()
    .extrude(extrude_depth)
)

result.val().exportStl("MCTS.stl")