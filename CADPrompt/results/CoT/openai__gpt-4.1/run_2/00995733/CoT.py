import cadquery as cq

# Parameters
depth = 0.018672
horizontal_length = 0.024896
vertical_total_length = 0.752339

# Spline curve parameters
spline_height = 0.1 * vertical_total_length  # Curve height (adjust for gentle curve)
spline_length = 0.25 * vertical_total_length  # Length of the curved section
straight_length = vertical_total_length - spline_length

# Start a sketch on the XY plane
result = (
    cq.Workplane("XY")
    # Start at the origin
    .moveTo(0, 0)
    # Draw horizontal section
    .lineTo(horizontal_length, 0)
    # Draw a spline curve for the bottom of the L
    .spline([
        (horizontal_length + 0.25 * spline_length, 0.25 * spline_height),
        (horizontal_length + 0.5 * spline_length, 0.5 * spline_height),
        (horizontal_length, spline_length)
    ])
    # Draw the straight vertical section
    .lineTo(horizontal_length, vertical_total_length)
    # Close the profile with a line back to origin
    .lineTo(0, vertical_total_length)
    .lineTo(0, 0)
    # Extrude to the given depth
    .close()
    .extrude(depth)
)

# Export as STL
result.val().exportStl("CoT.stl")