from cadquery import cq

def create_square_with_rectangular_hole():
    # Create a square with dimensions 1.5 units in length and width, and 0.0255 units in height
    square = (cq.Workplane("XY")
                .rect(1.5, 1.5)
                .extrude(0.0255))

    # Create a smaller empty rectangle in the center of the square, with dimensions 0.12 units in length and 0.24 units in width, and the same height as the square
    rect_hole = (cq.Workplane("XY")
                  .rect(0.12, 0.24)
                  .extrude(0.0255))

    # Subtract the rectangle from the square to create a hole
    result = square - rect_hole

    return result

result = create_square_with_rectangular_hole()
result.val().exportStl("CoT.stl")