# Import the necessary library
from cadquery import cq

# Define a function to create a 3D object
def create_3d_object():
    # Define the dimensions of the rectangle
    length = 0.058594
    width = 0.75
    height = 0.216797
    
    # Calculate the fillet radius
    fillet_radius = 0.01  # Changed to a smaller value to avoid errors
    
    # Create a sketch of the rectangle
    rect = cq.Workplane("XY").rect(length, width)
    
    # Extrude the 2D rectangle to create a 3D object
    obj = rect.extrude(height)
    
    # Apply fillets to two corners on one of the longer edges of the rectangle
    obj = obj.fillet(fillet_radius)
    
    # Position the resulting 3D object in the desired location and orientation within the CAD environment
    obj = obj.translate((0, 0, 0))  # You can change this to your desired location
    
    return obj

# Create the 3D object and save it as an STL file
obj = create_3d_object()
result = obj.val().exportStl("MCTS.stl")