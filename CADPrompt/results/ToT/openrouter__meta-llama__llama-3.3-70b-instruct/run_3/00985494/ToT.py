from cadquery import cq

def create_trapezoid_prism():
    # Define the dimensions of the trapezoid base
    base_length = 0.495408
    top_length = 0.148743
    height = 0.233091
    width = 0.744939

    # Create a new CADQuery assembly
    trap = cq.Workplane("XY").moveTo(-base_length/2, -height/2).lineTo(base_length/2, -height/2).lineTo(top_length/2, height/2).lineTo(-top_length/2, height/2).close()

    # Extrude the trapezoid to form the prism
    prism = trap.extrude(width)

    return prism

# Create the trapezoid prism and export it to an STL file
result = create_trapezoid_prism()
result.val().exportStl("ToT.stl")