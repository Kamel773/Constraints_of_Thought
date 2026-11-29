# Import the necessary library
from cadquery import cq

# Define a function to create a rectangular object with filleted corners
def create_rectangular_object():
    # Define the dimensions of the rectangle
    length = 0.058594
    width = 0.75
    height = 0.216797
    
    # Calculate the fillet radius
    fillet_radius = 0.01  # Corrected fillet radius
    
    # Sketch a rectangle with the given dimensions
    rect = cq.Workplane("XY").rect(length, width).extrude(height)
    
    # Fillet all corners of the rectangle
    filleted_rect = rect.fillet(fillet_radius)
    
    # The filleted rectangle is already a 3D object, so no need for extrusion
    result = filleted_rect
    
    # Position the resulting 3D rectangular object in the desired location and orientation
    # For simplicity, we will center the object at the origin
    centered_result = result.translate((0, 0, 0))
    
    return centered_result

result = create_rectangular_object()
print(result.val().exportStl("MCTS.stl"))