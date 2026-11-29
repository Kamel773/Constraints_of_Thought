from cadquery import cq

def create_trapezoidal_prism():
    # Define the base dimensions of the trapezoid
    base_length = 1.49593
    top_length = 0.910569
    height = 0.382114
    center_x = 0
    shift_x = 0.026423
    width = 0.589754

    # Create the trapezoidal face with specified dimensions and position
    trap = (cq.Workplane("XY")
           .rect(base_length/2, height, forConstruction=True)
           .workplane(offset=-height)
           .rect(top_length/2, height, forConstruction=True)
           .workplane(offset=height)
           .polyline(
               [(base_length/2, 0), (top_length/2, height), (-top_length/2, height), (-base_length/2, 0)])
           .close()
           .extrude(width)
           .translate((shift_x, 0, 0)))

    return trap

# Create and export the trapezoidal prism
result = create_trapezoidal_prism().val()
result.exportStl("Const.stl")