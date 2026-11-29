from cadquery import cq

def create_3d_object():
    # Define the dimensions of the rectangle
    length = 0.058594
    width = 0.75
    height = 0.216797
    
    # Calculate the fillet radius
    fillet_radius = 0.01  
    
    # Create a 2D rectangle
    rect = cq.Workplane("XY").rect(length, width)
    
    # Extrude the 2D shape to create a 3D object
    obj = rect.extrude(height)
    
    # Add filleted corners to two corners on one of the longer edges
    filleted_obj = obj.edges("<Z").fillet(fillet_radius)
    
    return filleted_obj

# Create the 3D object and export it to an STL file
result = create_3d_object()
result.val().exportStl("ToT.stl")