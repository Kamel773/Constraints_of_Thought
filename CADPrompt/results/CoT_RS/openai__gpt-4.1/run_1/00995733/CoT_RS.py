import cadquery as cq

# Parameters
d_horizontal = 0.024896  # Length of horizontal section
curve_length = 0.752339  # Approximate vertical curve length
extrude_depth = 0.018672 # Extrusion thickness

# Start from origin
sketch = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    # Draw the horizontal short segment
    .lineTo(d_horizontal, 0)
    # Draw a slightly curved vertical segment using a spline
    # Control points for spline: end of horizontal, mid control, and top point
    .spline([
        (d_horizontal, 0),
        (d_horizontal + 0.008, curve_length * 0.4),  # Control point, slightly to the right
        (d_horizontal, curve_length)                 # End of spline, back aligned vertically
    ])
    # Continue vertical straight segment (e.g., another 0.1 units)
    .lineTo(d_horizontal, curve_length + 0.1)
    # Close the L profile by returning horizontally to left
    .lineTo(0, curve_length + 0.1)
    # And back to the origin
    .close()
)

# Extrude the sketch
result = sketch.extrude(extrude_depth)

# Export to STL
result.val().exportStl("CoT_RS.stl")
