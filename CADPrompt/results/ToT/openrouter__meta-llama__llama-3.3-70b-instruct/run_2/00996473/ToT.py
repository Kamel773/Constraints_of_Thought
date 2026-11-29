from cadquery import cq

def create_part():
    # Create the rectangle
    rect = (cq.Workplane("XY")
              .rect(1.5, 0.40625)
              .extrude(0.023438))

    # Create the cylindrical holes
    hole1 = (cq.Workplane("XY")
            .circle(0.046875/2)
            .extrude(0.023438))
    hole2 = hole1
    hole3 = hole1

    # Position the holes
    hole1 = hole1.translate((0.242188 + 0.039062, 0.048699, 0))
    hole2 = hole2.translate((1.5 - 0.242228 - 0.039062, 0.048699, 0))
    hole3 = hole3.translate((1.5 - 0.242228 - 0.039062, 0.40625 - 0.048699, 0))

    # Create the part by subtracting the holes from the rectangle
    part = rect - hole1 - hole2 - hole3

    # Translate the part to align with the origin
    part = part.translate((0, 0, -0.023438/2))

    return part

# Save the part to an STL file
result = create_part().val().exportStl("ToT.stl")