from cadquery import cq

def create_rectangular_object():
    # Create a sketch of a rectangle
    rect = cq.Workplane("XY").rect(1.125, 1.5)
    # Extrude the rectangle to a height of 0.039474 units
    obj = rect.extrude(0.039474)
    # Add two small holes on the left side of the rectangle
    hole1 = cq.Workplane("XY").circle(0.059211/2).extrude(0.039474)
    hole2 = hole1.translate((0, 1.5 - 2*0.098684, 0))
    obj = obj.cut(hole1.translate((0.108553, 0.098684, 0)))
    obj = obj.cut(hole2.translate((0.108553, 0, 0)))
    return obj

# Save the output as an STL file
result = create_rectangular_object()
result.val().exportStl("ToT.stl")