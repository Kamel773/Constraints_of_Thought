from cadquery import cq


def create_3d_object():
    # Create the top profile of the object, a square with a length of 1.1056 units and a width of1.22951 units
    square = cq.Workplane("XY").rect(1.1056,1.22951)
    
    # Add two small rectangles on both the left and right edges of the square
    left_rect = cq.Workplane("XY").rect(0.368852, 0.122951).center(0.55278, 0)
    right_rect = cq.Workplane("XY").rect(0.368852, 0.122951).center(-0.55278,0)
    
    # Combine the square and rectangles into a single sketch
    sketch = square.union(left_rect).union(right_rect)
    
    # Extrude the sketch to a depth of 0.122951 units to form the final 3D object
    obj = sketch.extrude(0.122951)
    
    return obj

# Save the output as an STL file
result = create_3d_object().val().exportStl("CoT_RS.stl")