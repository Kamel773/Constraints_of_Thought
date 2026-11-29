from cadquery import cq

def create_trapezoid_prism():
    # Define the dimensions of the trapezium base
    base_length = 0.495408
    top_length = 0.148743
    height = 0.233091
    width = 0.744939

    # Create a new CadQuery assembly
    trap = cq.Workplane("XY").moveTo(-base_length/2, -height/2).lineTo(-top_length/2, height/2).lineTo(top_length/2, height/2).lineTo(base_length/2, -height/2).close()

    # Extrude the trapezium to form the prism
    trap = trap.extrude(width)

    # Return the resulting shape
    return trap

# Create the trapezoid prism and export it to an STL file
result = create_trapezoid_prism().val().exportStl("ToT.stl")