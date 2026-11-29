# Import the necessary library
from cadquery import cq

# Define a function to create a rectangular object
def create_rectangular_object():
    # Define the dimensions
    length = 5.8594  # increased length to make fillet_radius reasonable
    width = 7.5     # increased width to make fillet_radius reasonable
    height = 2.16797
    fillet_radius = 0.29297  # Ensure fillet radius is reasonable

    # Create a 2D rectangle
    rect = cq.Workplane("XY").rect(length, width)

    # Extrude the 2D shape to create a 3D object
    obj = rect.extrude(height)

    # Fillet two corners on one of the longer edges
    filleted_obj = obj.fillet(fillet_radius)

    return filleted_obj

# Create and export the object
obj = create_rectangular_object()
result = obj.val().exportStl("CoT.stl")