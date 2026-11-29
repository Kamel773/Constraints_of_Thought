from cadquery import cq


def create_l_shaped_object():
    # Create a 2D sketch of the L-shaped object
    s = cq.Sketch()
    s.segment((0, 0), (0.024896, 0))  # Horizontal section
    s.segment((0.024896, 0), (0.024896, 0.1))  # Vertical section
    s.segment((0.024896, 0.1), (0, 0.1))  # Horizontal section
    s.segment((0, 0.1), (0, 0.752339))  # Vertical section
    s.segment((0, 0.752339), (0, 0))  # Straight vertical section
    
    # Finish the sketch to create a 2D shape
    shape = s.close()
    
    # Extrude the L-shaped sketch to a depth of 0.018672 units
    result = cq.Workplane('XY').add(shape).extrude(0.018672)
    
    # Refine the curved section of the L-shaped object
    result = result.faces('>Z').fillet(0.001)
    
    # Position the L-shaped object in the desired orientation and location
    result = result.translate((0, 0, 0))
    
    return result

result = create_l_shaped_object()
print(result.val().exportStl("MCTS.stl"))