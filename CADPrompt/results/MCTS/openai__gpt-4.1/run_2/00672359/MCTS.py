import cadquery as cq

# Parameters
side = 0.32592      # Side length of the square
extrude_height = 0.023387  # Extrusion height

# Start a new workplane
result = (
    cq.Workplane("XY")
    # Draw the square
    .polyline([
        (0, 0),
        (side, 0),
        (side, side),
        (0, side),
        (0, 0)
    ])
    # Draw the right triangle attached to the top edge
    .polyline([
        (0, side),
        (side, side),
        (side, side + side),      # vertical leg
        (0, side),                # hypotenuse back to start
    ])
    .close()
    # Extrude the composite profile
    .extrude(extrude_height)
)

# Export to STL
result.val().exportStl("MCTS.stl")