import cadquery as cq

# Define parameters
square_size = 0.86802
extrude_height = 0.152284
semi_diameter = square_size
semi_radius = semi_diameter / 2

# Start a new workplane
result = (
    cq.Workplane("XY")
    # Draw the square, bottom-left corner at (-(s/2), -(s/2))
    .rect(square_size, square_size)
    # Move to the midpoint of the top edge to draw the semicircle
    .moveTo(0, square_size / 2)
    # Draw a semi-circle (arc from left to right, CCW, on top of the square)
    .radiusArc((semi_radius, square_size / 2), -semi_radius)  # Right end
    .threePointArc((0, square_size / 2 + semi_radius), (-semi_radius, square_size / 2))
    .close()
    # Extrude the combined profile
    .extrude(extrude_height)
)

# Export as STL
result.val().exportStl("MCTS.stl")