import cadquery as cq

# Parameters
horizontal_length = 0.024896
vertical_spline_length = 0.752339  # approximate
extrude_depth = 0.018672

# Sketch origin
start_point = (0.0, 0.0)

# Basic approximations for the spline curve:
# We'll use three points: start (end of horizontal), a control point to create the curve, and endpoint.
# Since exact curvature and end locations are not specified, we'll make an L with a smooth bend.

# Define points for the L profile
# 1. Origin
p0 = (0.0, 0.0)
# 2. End of horizontal section
p1 = (horizontal_length, 0.0)
# 3. Spline control point: a bit to the right and up for curvature
spline_ctrl = (horizontal_length + 0.015, vertical_spline_length * 0.3)
# 4. Spline end point: vertically above, at required length
p2 = (horizontal_length, vertical_spline_length)
# 5. End of vertical straight line
vertical_line_length = 0.06  # arbitrary small straight after curve
p3 = (horizontal_length, vertical_spline_length + vertical_line_length)

# Make the L-shape profile
sketch = (
    cq.Workplane("XY")
    .moveTo(*p0)
    .lineTo(*p1)  # Horizontal
    .spline([spline_ctrl, p2])  # Curved vertical section
    .lineTo(*p3)  # Straight vertical up
    .lineTo(*p0)  # Close back to origin
)

# Extrude to depth
result = sketch.close().extrude(extrude_depth)

# Export as STL
result.val().exportStl("Const.stl")