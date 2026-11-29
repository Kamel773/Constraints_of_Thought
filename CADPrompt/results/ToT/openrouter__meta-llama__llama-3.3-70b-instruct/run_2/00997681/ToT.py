from cadquery import cq

def create_3d_object():
    # Define the dimensions of the rectangle
    length = 0.058594
    width = 0.75
    height = 0.216797
    
    # Calculate the fillet radius
    fillet_radius = 0.01  # Assign a small fillet radius to avoid errors
    
    # Create a 2D rectangle
    rect = cq.Workplane("XY").rect(length, width)
    
    # Extrude the 2D shape to create a 3D object
    obj = rect.extrude(height)
    
    # Fillet two corners on one of the longer edges
    filleted_obj = obj.fillet(fillet_radius)
    
    # Export the 3D object as an STL file
    filleted_obj.val().exportStl("ToT.stl")

create_3d_object()