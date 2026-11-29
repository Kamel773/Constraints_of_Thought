from cadquery import cq

def create_pentagon_like_object():
    # Define the vertices of the pentagon-like shape
    vertices = [(0, 0), (0.725228, 0), (0.932436, 0.725228/4 + 0.0155), (1.05676, 0.725228/2), (0.932436, 0.725228 - (0.725228/4 + 0.0155)), (0.725228, 0.725228), (0, 0.725228)]
    
    # Create a CADQuery object
    s = cq.Workplane("XY").moveTo(vertices[0][0], vertices[0][1]).lineTo(vertices[1][0], vertices[1][1]).lineTo(vertices[2][0], vertices[2][1]).lineTo(vertices[3][0], vertices[3][1]).lineTo(vertices[4][0], vertices[4][1]).lineTo(vertices[5][0], vertices[5][1]).lineTo(vertices[6][0], vertices[6][1]).close()
    
    # Extrude the shape to the specified height
    s = s.extrude(0.103604)
    
    # Translate and rotate the object for proper orientation
    s = s.translate((0, 0, 0)).rotate((0, 0, 0), (0, 0, 1), 0)
    
    return s

# Create the pentagon-like object
pentagon_like_object = create_pentagon_like_object()

# Export the object as an STL file
pentagon_like_object.val().exportStl("ToT.stl")