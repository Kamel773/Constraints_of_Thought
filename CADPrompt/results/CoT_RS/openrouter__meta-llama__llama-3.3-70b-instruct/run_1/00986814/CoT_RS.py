from cadquery import cq

def create_object():
    # Create a sketch of the rectangle
    rect = cq.Workplane('XY').rect(0.25, 0.75)
    # Extrude the rectangle to the specified height
    rect = rect.extrude(0.02)
    # Draw two small circles on one end of the rectangle
    cyl1 = cq.Workplane('XY').circle(0.035).center(-0.1, 0.3).extrude(0.04)
    cyl2 = cq.Workplane('XY').circle(0.035).center(0.1, 0.3).extrude(0.04)
    # Combine the rectangle and cylinders
    obj = rect.union(cyl1).union(cyl2)
    return obj

obj = create_object()
result = obj.val().exportStl("CoT_RS.stl")