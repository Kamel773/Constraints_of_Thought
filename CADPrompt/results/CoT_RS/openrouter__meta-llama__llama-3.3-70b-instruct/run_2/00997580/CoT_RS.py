from cadquery import cq

def create_rectangular_object():
    # Create a sketch of the larger rectangle
    rect = cq.Workplane("XY").rect(1.125, 1.5)
    # Extrude the sketch to form the base object
    base_object = rect.extrude(0.06)
    # Create a sketch of the smaller rectangle on the top face of the base object
    slot = cq.Workplane("XY").rect(0.3825, 0.7575).center(1.125/2, 1.5/2)
    # Negatively extrude the sketch to form the slot
    slot = base_object.faces(">Z").workplane().rect(0.3825, 0.7575).center(0, 0).cutBlind(-0.03)
    # Return the resulting object
    return slot

result = create_rectangular_object()
result.val().exportStl("CoT_RS.stl")