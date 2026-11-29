from cadquery import cq


def create_trapezoid():
    # Define the dimensions of the trapezoid
    length = 0.75
    width =0.340821
    height =0.031444
    right_margin = 0.16366
    left_margin =0.117823
    offset =0.047166
    
    # Create the trapezoid shape
    trapezoid = (cq.Workplane("XY")
                 .polyline([(0,0), (length,0), (length - right_margin, width), (left_margin, width), (0,0)])
                 .close()
                 .extrude(height)
                 )
    
    # Create the trapezoidal hole
    hole = (cq.Workplane("XY")
            .polyline([(0,0), (length -2* offset,0), (length - 2 * offset - right_margin + offset, width - 2 * offset), (left_margin - offset, width - 2 * offset), (0,0)])
            .close()
            .extrude(height)
            )
    
    # Subtract the hole from the solid trapezoid
    final_trapezoid = trapezoid.cut(hole)
    
    return final_trapezoid

# Save the output as an STL file
result = create_trapezoid().val().exportStl("CoT.stl")