from cadquery import cq

def create_pentagon_like_object():
    # Define the coordinates for the vertices of the pentagon-like shape
    points = [(0, 0), (0.725228, 0), (0.932436, 0.725228/4 + 0.0155), (15676, 0.725228/2), (0.932436, 0.725228 - (0.725228/4 + 0.0155)), (0.725228, 0.725228), (0, 0.725228)]
    
    # Create a polygon from the points
    pentagon_like_shape = cq.Workplane('XY').polyline(points).close()
    
    # Extrude the shape to the specified height
    pentagon_like_object = pentagon_like_shape.extrude(0.103604)
    
    # Translate and rotate the object for proper orientation
    # Since the specific translation and rotation are not provided in the description, we'll assume they are (0, 0, 0) and (0, 0, 0) respectively
    pentagon_like_object = pentagon_like_object.translate((0,0, 0)).rotate((0, 0, 0), (0, 0, 1), 0)
    
    return pentagon_like_object

# Create and export the object
pentagon_like_object = create_pentagon_like_object()
result = pentagon_like_object.val().exportStl("CoT.stl")