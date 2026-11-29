import cadquery as cq

# Dimensions
square_side = 0.32592
extrude_height = 0.023387

# Start a 2D sketch on the XY plane
sketch = (
    cq.Workplane("XY")
    # Sketch the square
    .polyline([
        (0, 0),
        (square_side, 0),
        (square_side, square_side),
        (0, square_side),
        (0, 0)
    ])
    # Move to the top-left corner of the square
    .moveTo(0, square_side)
    # Sketch the right triangle attached to the top edge
    .lineTo(square_side, square_side) # along top edge
    .lineTo(0, square_side + square_side) # vertical leg up from top-left
    .close()
)

# Extrude the profile
solid = sketch.extrude(extrude_height)

# Export as STL
solid.val().exportStl("MCTS.stl")