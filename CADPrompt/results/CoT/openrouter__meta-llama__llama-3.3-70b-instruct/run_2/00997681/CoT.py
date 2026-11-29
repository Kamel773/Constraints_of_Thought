from cadquery import cq

def create_3d_object():
    # Define the dimensions
    length = 0.058594
    width = 0.75
    height = 0.216797
    fillet_radius = height - 0.1875

    # Create a 2D rectangle
    rect = cq.Workplane("XY").rect(length, width)

    # Fillet two corners on one of the longer edges
    filleted_rect = rect.fillet(fillet_radius, "%s" % ("#" + str(1)))
    filleted_rect = filleted_rect.fillet(fillet_radius, "%s" % ("#" + str(3)))

    # Extrude the 2D shape to create the 3D object
    obj = filleted_rect.extrude(height)

    return obj

obj = create_3d_object()
result = obj.val().exportStl("CoT.stl")