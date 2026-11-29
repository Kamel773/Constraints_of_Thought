from cadquery import cq

def create_trapezoid_prism():
    # Define the dimensions of the trapezium base
    base_length = 0.495408
    top_length = 0.148743
    height = 0.233091
    width = 0.744939

    # Create a new CadQuery object
    trap = cq.Workplane("XY")

    # Draw the trapezium base
    trap = trap.moveTo(-base_length/2, height/2).lineTo(base_length/2, height/2).lineTo(top_length/2, -height/2).lineTo(-top_length/2, -height/2).close()

    # Extrude the trapezium base to form the prism
    trap = trap.extrude(width)

    return trap

# Create the trapezoid prism and export it as an STL file
result = create_trapezoid_prism()
result.val().exportStl("CoT_RS.stl")