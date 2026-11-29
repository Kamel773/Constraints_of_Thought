# Import the necessary library
from cadquery import cq

# Define the function to create a trapezoidal prism
def create_trapezoidal_prism():
    # Sketch a trapezoid with a base length of 1.49593 units and a top length of 0.910569 units,
    # and then position it centered and shifted 0.026423 units along the x-axis.
    trapezoid = (cq.Sketch()
              .segment((-(1.49593/2), 0.382114/2), ((1.49593/2), 0.382114/2))
              .segment(((1.49593/2), 0.382114/2), ((0.910569/2 + (1.49593-0.910569)/2), -0.382114/2))
              .segment(((0.910569/2 + (1.49593-0.910569)/2), -0.382114/2), (-(0.910569/2 + (1.49593-0.910569)/2), -0.382114/2))
              .segment((-(0.910569/2 + (1.49593-0.910569)/2), -0.382114/2), (-(1.49593/2), 0.382114/2))
              .close()
                 )
    
    # Extrude the trapezoidal sketch to a width of 0.589754 units to form the trapezoidal prism.
    prism = trapezoid.extrude(0.589754)
    
    # Cut the extruded prism to the specified height of 0.382114 units to finalize the trapezoidal prism shape.
    # Since we already defined the height in the sketch, no additional cutting is required.
    
    # Align the finalized trapezoidal prism with the origin to ensure accurate positioning and orientation for further modifications or assembly.
    # The trapezoid should be centered and shifted slightly along the x-axis by 0.026423 units.
    result = prism.translate((0.026423, 0, 0))
    
    return result

# Create the trapezoidal prism and export it to an STL file
result = create_trapezoidal_prism()
result.val().exportStl('MCTS.stl')