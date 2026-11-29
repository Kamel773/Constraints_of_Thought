from cadquery import cq

def create_rectangular_object():
    # Create a sketch of a rectangle
    rect = cq.Workplane("XY").rect(1.125, 1.5)
    # Extrude the rectangle to a height of 0.039474 units
    obj = rect.extrude(0.039474)
    # Add two small holes on the left side of the rectangle
    hole1 = cq.Workplane("XY").circle(0.059211/2).extrude(0.039474)
    hole2 = cq.Workplane("XY").circle(0.059211/2).extrude(0.039474)
    # Position the holes at the top and bottom of the object
    hole1 = hole1.translate((0.108553, 0.098684, 0))
    hole2 = hole2.translate((0.108553, -0.098684, 0))
    # Subtract the holes from the object
    obj = obj.cut(hole1)
    obj = obj.cut(hole2)
    return obj

# Create the object and export it as an STL file
result = create_rectangular_object()
result.val().exportStl("CoT.stl")