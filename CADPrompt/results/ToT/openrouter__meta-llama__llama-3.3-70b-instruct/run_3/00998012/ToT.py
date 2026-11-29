from cadquery import cq

def create_complex_object():
    # Create the base rectangle
    base_rect = cq.Workplane("XY").rect(0.9375, 1.5).extrude(0.375)
    
    # Create the L-shaped sketch
    l_shape = (cq.Workplane("XY")
                .moveTo(0, 0)
                .lineTo(0.234375, 0)
                .lineTo(0.234375, 0.328125)
                .lineTo(0.9375, 0.328125)
                .close()
                .extrude(0.375)
                .translate((0, 0, 0.375))
                )
    
    # Combine the base rectangle and the L-shaped block
    complex_object = base_rect.union(l_shape)
    
    # Center the object vertically
    complex_object = complex_object.translate((0, 0, -0.1875))
    
    return complex_object

# Export the object to an STL file
result = create_complex_object()
result.val().exportStl("ToT.stl")