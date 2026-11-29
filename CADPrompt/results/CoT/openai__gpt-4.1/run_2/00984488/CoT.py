import cadquery as cq

# Parameters
square_size = 0.86802
extrude_height = 0.152284
radius = square_size / 2

# Start new sketch on the XY plane
result = (
    cq.Workplane("XY")
    # Draw the square
    .rect(square_size, square_size)
    # Move to the center of the top edge to draw the semi-circle
    .workplane(offset=0).moveTo(0, square_size/2)
    # Draw the semicircle (arc from left to right)
    .radiusArc((square_size/2, 0), -radius)
    .lineTo(-square_size/2, 0)
    .close()
    # Extrude the complete profile
    .extrude(extrude_height)
)

# Export as STL
result.val().exportStl("CoT.stl")