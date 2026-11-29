from cadquery import cq

def create_rectangle_with_hole():
    # Create a rectangle
    rect = cq.Workplane("XY").rect(0.9, 1.5)
    # Extrude the rectangle
    rect = rect.extrude(0.75)
    # Create a circular hole
    hole = cq.Workplane("XY").move(0.9/2 - 0.075, 1.5/2).circle(0.45/2).extrude(0.75)
    # Subtract the hole from the rectangle
    result = rect.cut(hole)
    return result

# Save the result to an STL file
result = create_rectangle_with_hole()
result.val().exportStl("ToT.stl")