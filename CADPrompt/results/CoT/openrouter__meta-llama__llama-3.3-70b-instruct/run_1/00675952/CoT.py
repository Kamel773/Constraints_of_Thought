from cadquery import cq

def create_trapezoidal_prism():
    # Define the dimensions of the trapezoid
    base_length = 1.49593
    top_length = 0.910569
    height = 0.382114
    shift_x = 0.026423
    width = 0.589754

    # Create a new CadQuery object
    trap = cq.Workplane("XY").moveTo(shift_x, -height/2).lineTo(shift_x + base_length, -height/2).lineTo(shift_x + top_length, height/2).lineTo(shift_x, height/2).close()

    # Extrude the trapezoid to form the prism
    trap = trap.extrude(width)

    return trap

# Create the trapezoidal prism and export it as an STL file
result = create_trapezoidal_prism()
result.val().exportStl("CoT.stl")