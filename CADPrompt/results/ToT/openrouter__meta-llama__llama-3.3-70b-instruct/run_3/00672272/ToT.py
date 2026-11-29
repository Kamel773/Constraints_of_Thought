from cadquery import cq

def create_object():
    # Create a long, rectangular object
    rect = (cq.Workplane("XY")
            .rect(0.647727, 0.051136)
            .extrude(0.025568))

    # Calculate dimensions for small squares
    square_length = 0.647727 / 16
    square_height = 0.025568 / 3

    # Create two small squares
    square1 = (cq.Workplane("XY")
              .rect(square_length, 0.051136)
              .extrude(square_height)
              .translate((0.647727/2 - square_length/2, 0, 0)))

    square2 = (cq.Workplane("XY")
              .rect(square_length, 0.051136)
              .extrude(square_height)
              .translate((0.647727/2 - square_length/2, -0.051136, 0)))

    # Combine the rectangle and squares
    result = rect.union(square1).union(square2)

    return result

# Save the output as an STL file
result = create_object()
result.val().exportStl("ToT.stl")