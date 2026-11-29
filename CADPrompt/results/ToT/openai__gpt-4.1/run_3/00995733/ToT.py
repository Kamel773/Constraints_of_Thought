import cadquery as cq

# Parameters
depth = 0.018672
horiz_length = 0.024896
vert_curve_length = 0.752339
# For demonstration, let's make the straight part after the curve another 0.1 units
straight_length = 0.1

# Sketch the L shape
result = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    # Draw the short horizontal segment
    .lineTo(horiz_length, 0)
    # Spline curve upward for the vertical part
    .spline(
        [
            (horiz_length + 0.01, vert_curve_length * 0.4),
            (horiz_length - 0.005, vert_curve_length * 0.8),
            (horiz_length, vert_curve_length)
        ]
    )
    # Straight segment after the curve
    .lineTo(horiz_length, vert_curve_length + straight_length)
    # Optionally, close the profile to make a thin bar (width 0.01 units)
    .lineTo(0, vert_curve_length + straight_length)
    .close()
    .extrude(depth)
)

# Export as STL
result.val().exportStl("ToT.stl")