import cadquery as cq


def create_model():
    # Create the first rectangle
    rect1 = cq.Workplane('XY').rect(0.75, 0.0018).extrude(0.84)
    
    # Create the second rectangle and translate it
    rect2 = cq.Workplane('XY').rect(0.021, 0.021).translate((0.75+0.021, 0.0018)).extrude(0.84)
    
    # Create the third rectangle and translate it
    rect3 = cq.Workplane('XY').rect(0.0192, 0.0192).translate((0.75-0.021, 0.0018+0.021)).extrude(0.84)
    
    # Combine the rectangles using union
    result = rect1.union(rect2).union(rect3)
    
    return result

# Export the result as an STL file
result = create_model()
result.val().exportStl('CoV.stl')