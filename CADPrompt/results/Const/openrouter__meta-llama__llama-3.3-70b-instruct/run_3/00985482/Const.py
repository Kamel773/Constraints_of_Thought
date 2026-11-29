from cadquery import cq

# Define the outer trapezoid dimensions
length = 0.75
width = 0.340821
height = 0.031444
right_margin = 0.16366
left_margin = 0.117823

# Sketch the outer trapezoid shape
outer_trapezoid = (cq.Workplane("XY")
                    .rect(length, width)
                    .extrude(height)
                    )

# Define the inner trapezoidal hole dimensions with an offset
hole_length = length - 2*0.047166
hole_width = width - 2*0.047166
hole_height = height
hole_right_margin = right_margin - 0.047166
hole_left_margin = left_margin - 0.047166

# Sketch the inner trapezoidal hole
inner_trapezoid_hole = (cq.Workplane("XY")
                         .rect(hole_length, hole_width)
                         .extrude(hole_height)
                         )

# Perform the Boolean subtraction to create the final 3D object
result = outer_trapezoid.cut(inner_trapezoid_hole)

# Export the result as an STL file
result.val().exportStl("Const.stl")