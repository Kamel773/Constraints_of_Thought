import cadquery as cq

# Dimensions
square_size = 0.86802
extrude_height = 0.152284
radius = square_size / 2

# Create a workplane
result = (
    cq.Workplane("XY")
    # Draw the square
    .rect(square_size, square_size)
    # Move to the top center of the square
    .moveTo(0, square_size / 2)
    # Draw the semicircle (half of a circle)
    .threePointArc((radius, square_size / 2 + radius), (0, square_size / 2 + radius))
    .threePointArc((-radius, square_size / 2 + radius), (0, square_size / 2))
    .close()
    # Extrude the combined profile
    .extrude(extrude_height)
)

# Export the result as STL
result.val().exportStl("CoT_RS.stl")