from cadquery import cq


def create_l_shape():
    # Step 1: Sketch a rectangle with a length of 0.75 units and a width of 0.75 units to form the base of the L shape.
    base_sketch = cq.Sketch()
    base_sketch = base_sketch.rect(0.75, 0.75)
    
    # Step 2: Sketch a smaller rectangle with a length of 0.75 units and a width of 0.1875 units to form the vertical part of the L shape, positioned at one end of the base sketch.
    vertical_sketch = cq.Sketch()
    vertical_sketch = vertical_sketch.rect(0.75, 0.1875)
    # The translate function should be applied after the rectangle is created in the sketch.
    # However, cadquery's Sketch object does not support a translate method directly.
    # We can achieve the translation by applying it to the Workplane before creating the sketch.
    # Here, I'm assuming that the vertical sketch should be translated 0.5625 units in the Y direction.
    vertical_workplane = cq.Workplane("XY").moveTo(0, 0.5625)
    vertical_face = vertical_workplane.rect(0.75, 0.1875).val()
    base_face = base_sketch.val()
    
    # Combine the two faces
    # Since cadquery does not directly support union operation between faces, we should create a compound.
    combined_compound = base_face.union(vertical_face)
    
    # Step 3: Extrude the combined sketch of the base and vertical part to a height of 0.1875 units to form the L shaped object.
    l_shape = combined_compound.extrude(0.1875)
    
    # Step 4: Position the L shaped object in the desired orientation and location within the CAD environment.
    # For simplicity, we'll just use the default orientation and location.
    return l_shape

result = create_l_shape()
result.val().exportStl("MCTS.stl")