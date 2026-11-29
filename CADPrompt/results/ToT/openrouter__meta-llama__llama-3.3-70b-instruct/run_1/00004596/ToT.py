from cadquery import cq

def create_cylinder():
    # Create a new CADQuery assembly
    result = cq.Workplane("XY").circle(0.375).extrude(1.5)
    # Create a hole in the cylinder
    hole = cq.Workplane("XY").circle(0.15625).extrude(1.5)
    # Subtract the hole from the cylinder
    result = result.cut(hole)
    return result

cylinder = create_cylinder()
# Export the result as an STL file
result = cylinder.val().exportStl("ToT.stl")