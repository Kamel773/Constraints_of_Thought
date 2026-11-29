import cadquery as cq

# Parameters
horiz_length = 0.024896  # Length of horizontal section
vert_curve_length = 0.752339  # Length along curve for vertical section
thickness = 0.018672  # Extrusion depth
horiz_width = 0.02  # Width of the horizontal part (arbitrary, for visibility)
vert_width = 0.02   # Width of the vertical part (arbitrary, for visibility)

# Points for the 'L' profile
# Start at origin, draw horizontal segment, then spline curve upwards, then vertical
p0 = (0, 0)
p1 = (horiz_length, 0)
# Spline: control points to create slight curve to the left
p2 = (horiz_length + 0.01, vert_curve_length * 0.5)
p3 = (horiz_length - 0.015, vert_curve_length)
p4 = (horiz_length - 0.015, vert_curve_length + 0.1)  # Extend vertical a bit beyond the curve
# Close the profile with thickness
p5 = (horiz_length - vert_width, vert_curve_length + 0.1)
p6 = (horiz_length - vert_width, 0.02)
p7 = (0, 0.02)

# Build the sketch
result = (
    cq.Workplane("XY")
    .moveTo(*p0)
    .lineTo(*p1)
    .spline([p2, p3])
    .lineTo(*p4)
    .lineTo(*p5)
    .lineTo(*p6)
    .lineTo(*p7)
    .close()
    .extrude(thickness)
)

# Export STL
result.val().exportStl("CoT_RS.stl")
