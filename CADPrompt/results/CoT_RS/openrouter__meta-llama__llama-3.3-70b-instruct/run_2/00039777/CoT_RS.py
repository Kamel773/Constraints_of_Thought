from cadquery import cq

def create_pentagon_like_object():
    # Define the vertices of the pentagon-like shape
    vertices = [(0, 0), (0.725228, 0), (0.932436, 0.725228/4 + 0.0155), (15676, 0.725228/2), (0.932436, 0.725228 - (0.725228/4 + 0.0155)), (0.725228, 0.725228), (0, 0.725228)]
    
    # Create a polygon with the defined vertices
    pentagon = cq.Workplane("XY").polyline(vertices).close()
    
    # Extrude the polygon to the specified height
    pentagon_extruded = pentagon.extrude(0.103604)
    
    # Translate and rotate the extruded object for proper orientation
    result = pentagon_extruded.translate((0,0, 0)).rotate((0, 0, 0), (1, 0, 0), 0)
    
    return result

result = create_pentagon_like_object()
result.val().exportStl("CoT_RS.stl")