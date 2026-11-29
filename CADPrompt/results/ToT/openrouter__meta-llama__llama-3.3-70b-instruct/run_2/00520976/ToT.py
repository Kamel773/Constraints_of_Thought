from cadquery import cq

def create_3d_object():
    # Sketch a square in the X-Y plane with dimensions 0.75 units by 0.75 units
    s = cq.Workplane("XY").rect(0.75, 0.75)
    # Extrude the square along the Z-axis to a height of 0.25 units
    result = s.extrude(0.25)
    
    # Sketch another square at the top-right corner of the original square with dimensions approximately 0.15 units by 0.15 units
    s2 = cq.Workplane("XY").rect(0.15, 0.15).translate((0.75-0.15, 0.75-0.15, 0.25))
    # Negatively extrude this smaller square by 0.5 units
    cut = s2.extrude(-0.5)
    
    # Subtract the smaller square from the original object
    result = result.cut(cut)
    return result

# Save the output with.val().exportStl("ToT.stl")
result = create_3d_object()
result.val().exportStl("ToT.stl")