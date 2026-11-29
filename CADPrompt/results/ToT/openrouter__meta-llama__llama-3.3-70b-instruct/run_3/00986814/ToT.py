from cadquery import cq

def create_3d_object():
    # Create a sketch of the rectangle
    rect = cq.Workplane("XY").rect(0.25, 0.75)
    
    # Extrude the rectangle to the specified height
    rect = rect.extrude(0.02)
    
    # Draw two small circles on one end of the rectangle
    cyl1 = cq.Workplane("XY").moveTo(0.1, 0.3).circle(0.035).extrude(0.04)
    cyl2 = cq.Workplane("XY").moveTo(0.1, 0.5).circle(0.035).extrude(0.04)
    
    # Combine the rectangle and the two cylinders
    obj = rect.union(cyl1).union(cyl2)
    
    return obj

# Save the output as an STL file
result = create_3d_object()
result.val().exportStl("ToT.stl")