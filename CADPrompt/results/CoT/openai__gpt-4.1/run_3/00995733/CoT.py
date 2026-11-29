import cadquery as cq

# Parameters
depth = 0.018672
horiz_len = 0.024896
curve_len = 0.752339
curve_height = 0.1  # Adjust for curvature, can be tweaked
vert_len = 0.15    # Length of the straight vertical after the curve

# Start a 2D sketch
sketch = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    # Draw the short horizontal base of the L
    .lineTo(horiz_len, 0)
    # Draw a spline for the vertical with a slight curve
    .spline([
        (horiz_len + 0.05, curve_height),
        (horiz_len, curve_len)  # end point of the spline
    ], tangents=[(1, 0), (0, 1)])
    # Continue upwards with a straight vertical section
    .lineTo(horiz_len, curve_len + vert_len)
    # Optionally, close the L with a very thin width (e.g., 0.01 units) for clarity
    .lineTo(0, curve_len + vert_len)
    .close()
)

# Extrude the sketch to make the 3D object
result = sketch.extrude(depth)

# Export as STL
result.val().exportStl("CoT.stl")
