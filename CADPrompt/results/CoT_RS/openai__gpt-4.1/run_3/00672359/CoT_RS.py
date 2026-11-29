import cadquery as cq

# Parameters
side = 0.32592      # side length of square and triangle legs
extrude_height = 0.023387

# Start a new workplane
result = (
    cq.Workplane('XY')
    # Draw the square
    .polyline([
        (0, 0),
        (side, 0),
        (side, side),
        (0, side),
        (0, 0)
    ])
    # Draw the right triangle attached to the top of the square
    .polyline([
        (0, side),
        (side, side),
        (side, side + side),    # vertical up from top-right
        (0, side),              # back to top-left
    ])
    .close()
    # Extrude the composite shape
    .extrude(extrude_height)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")