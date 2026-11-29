from cadquery import cq

def create_complex_object():
    # Create a sketch of a rectangle
    rect = cq.Workplane("XY").rect(0.399631, 0.091591)
    
    # Create a semi-hexagonal section
    semi_hex = (
        cq.Workplane("XY")
        .moveTo(0, 0)
        .lineTo(0.188808/2, 0)
        .lineTo(0.188808, 0.091591/2)
        .lineTo(0.188808/2, 0.091591)
        .lineTo(0, 0.091591)
        .close()
        .extrude(0.399631*2/3)
    )
    
    # Attach the semi-hexagonal section to the rectangle
    combined = rect.union(semi_hex)
    
    # Extrude the combined sketch
    result = combined.extrude(0.133054)
    
    return result

result = create_complex_object()
result.val().exportStl("ToT.stl")