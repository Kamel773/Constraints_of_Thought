from cadquery import cq

def create_3d_object():
    # Create a new CadQuery assembly
    assembly = cq.Assembly()
    
    # Create a thin rectangle with a length of 0.75 units and a minimal height of 0.0018 units
    rect = cq.Workplane("XY").rect(0.75, 0.0018)
    
    # Create a square with a side length of about half the width of the rectangle (0.021 units)
    square1 = cq.Workplane("XY").moveTo(0.75/2 - 0.021/2, 0.0018).rect(0.021, 0.021)
    
    # Create another square that is slightly smaller (side length of 0.0192 units)
    square2 = cq.Workplane("XY").moveTo(0.75/2 - 0.0192/2, 0.0018 + 0.021).rect(0.0192, 0.0192)
    
    # Combine the shapes to form a closed shape
    profile = rect.union(square1).union(square2)
    
    # Extrude the profile to a depth of about 20 times the width of the rectangle (0.84 units)
    obj = profile.extrude(0.84)
    
    # Return the resulting 3D object
    return obj

# Create the 3D object and export it as an STL file
result = create_3d_object().val().exportStl("CoT.stl")