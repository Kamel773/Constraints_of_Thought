from cadquery import cq


def create_3d_object():
    # Define the dimensions of the rectangle
    length = 0.058594
    width = 0.75
    height = 0.216797
    
    # Calculate the fillet radius
    fillet_radius = 0.029297  # Ensure the fillet radius is a positive value
    
    # Create a 2D rectangle
    rect = cq.Workplane("XY").rect(length, width)
    
    # Add filleted corners to two corners on one of the longer edges
    filleted_rect = rect.fillet(fillet_radius)
    
    # Extrude the modified 2D shape to create the 3D object
    obj = filleted_rect.extrude(height).val()
    
    return obj

# Create and export the 3D object
obj = create_3d_object()
result = obj.exportStl("ToT.stl")