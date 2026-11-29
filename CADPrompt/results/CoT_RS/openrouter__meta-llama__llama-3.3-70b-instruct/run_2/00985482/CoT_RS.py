from cadquery import cq

def create_trapezoid():
    # Define the dimensions of the trapezoid
    length = 0.75
    width = 0.340821
    height = 0.031444
    right_margin = 0.16366
    left_margin = 0.117823
    offset = 0.047166

    # Create the trapezoid shape
    trapezoid = (cq.Workplane("XY")
                 .rect(length, width)
                 .translate((0, (width - (length - right_margin - left_margin)) / 2))
                 .extrude(height)
                 )

    # Create the trapezoidal hole
    hole = (cq.Workplane("XY")
            .rect(length - 2 * offset, width - 2 * offset)
            .translate((offset, (width - (length - right_margin - left_margin)) / 2 + offset))
            .extrude(height)
            )

    # Subtract the hole from the trapezoid to create the final shape
    result = trapezoid.cut(hole)

    return result

result = create_trapezoid()
print(result.val().exportStl("CoT_RS.stl"))