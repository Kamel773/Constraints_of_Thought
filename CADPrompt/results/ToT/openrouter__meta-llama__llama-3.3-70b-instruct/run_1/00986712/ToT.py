from cadquery import cq

def create_3d_object():
    # Create a sketch of a rectangle
    rect = cq.Workplane("XY").rect(0.875, 0.15)
    
    # Extrude the sketch to a height of 1.5 units
    extruded_rect = rect.extrude(1.5)
    
    # Fillet all corners of the rectangle
    filleted_rect = extruded_rect.fillet(0.01)
    
    # Create two small, evenly-spaced circular holes on the same side as the rounded corners
    hole1 = cq.Workplane("XY").moveTo(-0.875/2 + 0.3/2 - 0.639071, -0.15/2 + 0.3/2 - 0.639071).circle(0.3/2).extrude(1.5)
    hole2 = cq.Workplane("XY").moveTo(0.875/2 - 0.3/2 - 0.639071, -0.15/2 + 0.3/2 - 0.639071).circle(0.3/2).extrude(1.5)
    
    # Subtract the holes from the extruded rectangle
    result = filleted_rect.cut(hole1).cut(hole2)
    
    return result

result = create_3d_object()
result.val().exportStl("ToT.stl")