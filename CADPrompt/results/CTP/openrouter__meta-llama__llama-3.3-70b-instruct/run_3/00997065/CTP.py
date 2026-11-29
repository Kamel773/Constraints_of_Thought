import cadquery as cq

def create_model():
    # Create a workplane in the XY plane
    result = cq.Workplane('XY')
    # Create a rectangle with dimensions 1.1056x 1.22951
    result = result.rect(1.1056, 1.22951).extrude(0.122951)
    # Fillet the edges of the rectangle
    result = result.edges('<Z').fillet(0.1)
    # Create a new workplane offset by half of0.368852
    result2 = result.workplane(offset=0.368852/2)
    # Create a rectangle with dimensions 1.76342 x0.368852
    result2 = result2.rect(1.76342, 0.368852).extrude(0.122951)
    # Create a new workplane offset by negative half of0.368852
    result3 = result.workplane(offset=-0.368852/2)
    # Create a rectangle with dimensions 1.76342 x0.368852
    result3 = result3.rect(1.76342, 0.368852).extrude(0.122951)
    # Combine the three rectangles
    result = result.union(result2).union(result3)
    # Export the result as an STL file
    result.val().exportStl('CTP.stl')

create_model()