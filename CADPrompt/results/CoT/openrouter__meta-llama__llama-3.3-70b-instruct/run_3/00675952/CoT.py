from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane('XY')

# Define the dimensions of the trapezoid
base_length = 1.49593
-top_length = 0.910569
height = 0.382114
shift_x = 0.026423
width = 0.589754

# Create the trapezoidal face
trap = result.moveTo(-base_length/2 + shift_x, -height/2).lineTo(-top_length/2 + shift_x, height/2).lineTo(top_length/2 + shift_x, height/2).lineTo(base_length/2 + shift_x, -height/2).close()

# Extrude the trapezoidal face to form the prism
prism = trap.extrude(width)

# Save the result as an STL file
prism.val().exportStl("CoT.stl")