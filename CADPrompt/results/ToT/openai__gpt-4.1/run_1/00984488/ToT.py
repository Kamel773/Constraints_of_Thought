import cadquery as cq

# Parameters
dim = 0.86802
height = 0.152284
radius = dim / 2

# Start a workplane
result = (
    cq.Workplane("XY")
    # Draw the square
    .rect(dim, dim)
    # Move to the top center of the square
    .moveTo(0, dim / 2)
    # Draw a semicircle (CW from left to right)
    .radiusArc((0, dim / 2 + radius), radius)
    .radiusArc((0, dim / 2), radius)
    # Close the profile
    .close()
    # Extrude
    .extrude(height)
)

# Export to STL
result.val().exportStl("ToT.stl")