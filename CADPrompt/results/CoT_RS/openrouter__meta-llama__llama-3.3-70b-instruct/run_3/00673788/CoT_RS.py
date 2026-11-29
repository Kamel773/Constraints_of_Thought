from cadquery import cq

def create_model():
    # Create a large square with dimensions 1.5 by 1.5 units
    square = cq.Workplane("XY").rect(1.5, 1.5)
    
    # Extrude the square to a height of 0.09375 units
    square = square.extrude(0.09375)
    
    # Create a large right triangle to cut out from the bottom-right corner of the rectangle
    triangle = (cq.Workplane("XY")
                 .moveTo(1.5 - 1.3125, 0)
                 .lineTo(1.5, 0)
                 .lineTo(1.5, 1.5 - 1.125)
                 .close()
                 .extrude(0.09375))
    
    # Cut out the triangle from the square
    result = square.cut(triangle)
    
    return result

# Save the output as an STL file
result = create_model()
result.val().exportStl("CoT_RS.stl")