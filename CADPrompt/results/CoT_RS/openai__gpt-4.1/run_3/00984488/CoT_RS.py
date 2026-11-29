import cadquery as cq

# Parameters
square_size = 0.86802
extrude_height = 0.152284
radius = square_size / 2

# Start a new workplane
result = (
    cq.Workplane("XY")
    # Draw the square
    .rect(square_size, square_size)
    # Draw the semicircle attached to the top edge
    .moveTo(0, square_size/2)  # move to the top center of the square
    .radiusArc((radius, square_size/2), radius)  # right arc endpoint
    .radiusArc((0, square_size/2), radius)  # back to start (left endpoint)
    # Note: We'll use .close() to ensure the wire is closed
    .close()
    # Extrude the combined profile
    .extrude(extrude_height)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")