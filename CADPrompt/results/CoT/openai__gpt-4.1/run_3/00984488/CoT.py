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
    # Move to the top center of the square
    .moveTo(0, square_size / 2)
    # Draw the semicircle (arc from left to right)
    .threePointArc((radius, square_size / 2 + radius), (0, square_size / 2 + 2 * radius))
    .threePointArc((-radius, square_size / 2 + radius), (0, square_size / 2))
    # Close the profile
    .close()
    # Extrude
    .extrude(extrude_height)
)

# Export as STL
result.val().exportStl("CoT.stl")