from cadquery import cq

def create_complex_object():
    # Create the base rectangle
    base_rect = cq.Workplane("XY").rect(0.9375, 1.5).extrude(0.375)
    
    # Create the L-shaped sketch
    l_sketch = (cq.Workplane("XY")
                .moveTo(0, 0)
                .lineTo(0.234375, 0)
                .lineTo(0.234375, 0.328125)
                .lineTo(0.9375 + 0.234375, 0.328125)
                .close()
                .extrude(0.375))
    
    # Position the L-shaped sketch on top of the rectangle
    l_sketch = l_sketch.translate((0, 0, 0.375))
    
    # Combine the base rectangle and the L-shaped block
    complex_object = base_rect.union(l_sketch)
    
    # Center the entire structure by translating it vertically
    complex_object = complex_object.translate((0, 0, -0.1875))
    
    return complex_object

result = create_complex_object()
result.val().exportStl("ToT.stl")