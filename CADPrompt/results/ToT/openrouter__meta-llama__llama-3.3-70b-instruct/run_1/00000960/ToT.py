from cadquery import cq

def create_rectangles():
    # Create the first rectangle
    rect1 = (cq.Workplane("XY")
               .rect(0.75, 0.75)
               .extrude(0.00195))

    # Create the second rectangle
    rect2 = (cq.Workplane("XY")
               .translate((0.75, 0))  # position at the right edge of rect1
               .rect(0.281257, 0.0625)
               .extrude(0.00195))

    # Position rect2 halfway up rect1
    rect2 = rect2.translate((0, 0.00195/2))

    # Combine the two rectangles
    result = rect1.union(rect2)

    return result

# Save the result to an STL file
result = create_rectangles()
result.val().exportStl("ToT.stl")