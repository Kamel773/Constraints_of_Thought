from cadquery import cq

def create_rectangle_with_hole():
    # Create a rectangle
    rect = cq.Workplane("XY").rect(0.9, 1.5)
    # Extrude the rectangle
    rect = rect.extrude(0.75)
    # Create a circular hole
    hole = cq.Workplane("XY").circle(0.225).extrude(0.75)
    # Position the hole in the middle of the rectangle, offset towards the left
    hole = hole.translate((0.9/2 - 0.075, 1.5/2, 0))
    # Subtract the hole from the rectangle
    result = rect.cut(hole)
    return result

result = create_rectangle_with_hole()
result.val().exportStl("ToT.stl")