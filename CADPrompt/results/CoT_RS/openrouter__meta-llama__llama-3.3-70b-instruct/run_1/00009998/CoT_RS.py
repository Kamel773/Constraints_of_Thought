from cadquery import cq

def create_model():
    # Create an extruded rectangle
    rect = cq.Workplane("XY").rect(0.333333, 66.667).extrude(0.083333)
    
    # Create a cylinder
    cyl = cq.Workplane("XY").circle(22.222).extrude(0.666667)
    
    # Position the cylinder on one side of the rectangle, close to the edge
    # and protruding from the top surface
    result = rect.union(cyl.translate([(0.333333 - 0.022222 - 0.001), 0, 0.083333]))
    
    return result

result = create_model()
print(result.val().exportStl("CoT_RS.stl"))