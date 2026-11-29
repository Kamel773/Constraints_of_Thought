import cadquery as cq
# Define the dimensions of the outer trapezoid
length = 0.75
width = 0.340821
height = 0.031444
right_margin = 0.16366
left_margin = 0.117823
offset = 0.047166

# Create the outer trapezoid
outer_trapezoid = (cq.Workplane('XY')
                     .rect(length, width)
                     .extrude(height)
                     )

# Create the inner trapezoidal hole by offsetting the edges of the outer trapezoid
inner_trapezoid = (cq.Workplane('XY')
                     .rect(length - 2 * offset, width - 2 * offset)
                     .extrude(height)
                     )

# Extrude the inner trapezoidal hole through the outer trapezoid
result = outer_trapezoid.cut(inner_trapezoid)

# Export the final solid as an STL file
result.val().exportStl("MCTS_with_CoT.stl")