import cadquery as cq

# Dimensions
square_side = 0.86802
semicircle_diameter = 0.86802
extrude_height = 0.152284
semicircle_radius = semicircle_diameter / 2

# Start a new sketch on the XY plane
result = (
    cq.Workplane("XY")
    # Draw the square centered at (0,0)
    .rect(square_side, square_side)
    # Move to the top edge center
    .moveTo(0, square_side / 2)
    # Draw a semicircle at the top edge
    .threePointArc(
        (semicircle_radius, square_side / 2),
        (0, square_side / 2 + semicircle_radius)
    )
    .threePointArc(
        (-semicircle_radius, square_side / 2),
        (0, square_side / 2)
    )
    # Close the profile
    .close()
    # Extrude the combined profile
    .extrude(extrude_height)
)

# Export as STL
result.val().exportStl("MCTS.stl")