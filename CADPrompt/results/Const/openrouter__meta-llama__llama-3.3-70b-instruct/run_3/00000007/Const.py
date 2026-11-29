from cadquery import cq

def create_3d_model():
    # Define the radius of the circular sketch
    radius = 0.75
    
    # Create a circular sketch with the defined radius
    circle = cq.Workplane("XY").circle(radius)
    
    # Define the height of the extrusion
    height = 0.20923
    
    # Extrude the circular sketch to the defined height
    model = circle.extrude(height)
    
    return model

# Create and export the 3D model
model = create_3d_model()
model.val().exportStl("Const.stl")