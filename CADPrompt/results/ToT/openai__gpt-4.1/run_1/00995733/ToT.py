import cadquery as cq

# Parameters
depth = 0.018672
horiz_length = 0.024896
curve_length = 0.752339

# Start the sketch at the origin
result = (
    cq.Workplane('XY')
    .moveTo(0, 0)
    # Draw the horizontal section
    .lineTo(horiz_length, 0)
    # Spline curve upwards, to represent the curved vertical section
    .spline([(horiz_length + 0.008, 0.15), (horiz_length + 0.015, 0.35), (horiz_length + 0.012, curve_length)])
    # Continue the vertical section with a straight line
    .lineTo(horiz_length, curve_length + 0.08)
    # Close the profile with a line back to the start
    .lineTo(0, curve_length + 0.08)
    .lineTo(0, 0)
    .close()
    .extrude(depth)
)
# Export as STL
result.val().exportStl("ToT.stl")