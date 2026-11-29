from cadquery import cq

def create_rectangular_object():
    # Create a new CadQuery assembly
    rect = cq.Workplane("XY").rect(1.5, 0.004152).extrude(0.720946)
    # Fillet the edges along the length
    rect = rect.edges("<>Y").fillet(0.077855)
    return rect

# Create the rectangular object and export it to an STL file
result = create_rectangular_object()
result.val().exportStl("ToT.stl")