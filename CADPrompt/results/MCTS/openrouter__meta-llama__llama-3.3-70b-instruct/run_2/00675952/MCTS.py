from cadquery import cq

def create_trapezoidal_prism():
    # Step 1: Sketch a trapezoidal face with the specified base and top lengths and height, centered and shifted along the x-axis as required.
    base_length = 1.49593
    top_length = 0.910569
    height = 0.382114
    shift_x = 0.026423
    width = 0.589754
    
    # Create a new CadQuery object for the base rectangle
    base = (cq.Workplane("XY")
           .rect(base_length, width, centered=True)
           .translate((shift_x, 0, 0)))
    
    # Create a new CadQuery object for the top rectangle
    top = (cq.Workplane("XY")
          .rect(top_length, width, centered=True)
          .translate((shift_x, 0, height)))
    
    # Step 2: Loft between the two rectangles to form the trapezoidal prism
    trap = base.loft([top])
    
    return trap

# Save the output with .val().exportStl("MCTS.stl")
result = create_trapezoidal_prism()
result.val().exportStl("MCTS.stl")