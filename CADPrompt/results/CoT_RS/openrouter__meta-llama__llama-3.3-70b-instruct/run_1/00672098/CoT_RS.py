from cadquery import cq


def create_u_shaped_object():
    # Create a rectangular base
    base = cq.Workplane("XY").rect(0.337772, 0.75).extrude(0.021792)
    
    # Create a smaller rectangle to subtract from the center of the base
    smaller_rect = cq.Workplane("XY").rect(0.337772 - 2 * 0.01816, 0.75 - 2 * 0.01816).extrude(0.021792)
    
    # Subtract the smaller rectangle from the base to form the "U" shape
    u_shape = base.cut(smaller_rect)
    
    # The extrude line is removed because it is unnecessary and would result in an error
    return u_shape

# Save the output as an STL file
result = create_u_shaped_object()
result.val().exportStl("CoT_RS.stl")