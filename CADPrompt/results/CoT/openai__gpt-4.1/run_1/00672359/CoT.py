import cadquery as cq

# Parameters
square_side = 0.32592
extrude_height = 0.023387

# Start a new workplane
result = (
    cq.Workplane("XY")
    # Draw the square first
    .polyline([
        (0, 0),
        (square_side, 0),
        (square_side, square_side),
        (0, square_side),
        (0, 0)
    ])
    # Draw the right triangle attached to the top edge of the square
    .polyline([
        (0, square_side),
        (square_side, square_side),
        (square_side, square_side + square_side),  # Right angle at (square_side, square_side)
        (0, square_side)
    ])
    .close()
    .extrude(extrude_height)
)

# Export to STL
result.val().exportStl("CoT.stl")