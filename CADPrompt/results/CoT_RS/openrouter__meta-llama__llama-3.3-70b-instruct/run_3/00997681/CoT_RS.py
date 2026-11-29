from cadquery import cq

def create_3d_object():
    # Define the dimensions
    length = 0.058594
    width = 0.75
    height = 0.216797
    fillet_radius = 0.029297  # Ensure fillet_radius is not too large
    
    # Create a 2D rectangle
    rect = cq.Workplane("XY").rect(length, width)
    
    # Fillet two corners on one of the longer edges
    filleted_rect = rect.fillet(fillet_radius)
    
    # Extrude the modified 2D shape to create the 3D object
    obj = filleted_rect.extrude(height).val()
    
    return obj

# Create and export the 3D object
result = create_3d_object()
result.val().exportStl("CoT_RS.stl")