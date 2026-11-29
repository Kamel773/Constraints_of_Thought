import cadquery as cq

# Parameters
square_side = 0.32592
extrude_height = 0.023387

# Create the base square on the XY plane
result = (
    cq.Workplane("XY")
    .rect(square_side, square_side)
    .wires() # Select the square wire
    .toPending()
    .workplane(offset=0)
    .moveTo(0, square_side)
    .polyline([
        (square_side, square_side),  # top-right corner of square
        (square_side, square_side + square_side),  # top point of triangle
        (0, square_side)  # back to start
    ])
    .close() # This forms a triangle
    .combine() # Combine both wires (square and triangle) into a compound wire
)

# Extrude the combined (square + triangle) face
solid = result.extrude(extrude_height)

# Export to STL
solid.val().exportStl("CoT.stl")
