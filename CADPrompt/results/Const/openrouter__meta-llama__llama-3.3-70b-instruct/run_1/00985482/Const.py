# Import the necessary libraries
from cadquery import Assembly, Color, cq

# Define the dimensions of the outer trapezoid
length = 0.75
width = 0.340821
height = 0.031444
right_margin = 0.16366
left_margin = 0.117823

# Sketch the outer trapezoid shape
outer_trapezoid = (cq
    .Sketch()
    .rect(length, width)
    .vertices()
    .fillet(0.1)
    .wires()
    .toPending()
    .extrude(height)
)

# Define the dimensions of the inner trapezoidal hole
hole_length = length - 2*0.047166
hole_width = width - 2*0.047166
hole_height = height
hole_right_margin = right_margin - 0.047166
hole_left_margin = left_margin - 0.047166

# Sketch the inner trapezoidal hole
inner_trapezoidal_hole = (cq
    .Sketch()
    .rect(hole_length, hole_width)
    .vertices()
    .fillet(0.1)
    .wires()
    .toPending()
    .extrude(hole_height)
)

# Extrude the inner trapezoidal hole through the outer trapezoid
result = outer_trapezoid.cut(inner_trapezoidal_hole)

# Export the result as an STL file
result.val().exportStl("Const.stl")