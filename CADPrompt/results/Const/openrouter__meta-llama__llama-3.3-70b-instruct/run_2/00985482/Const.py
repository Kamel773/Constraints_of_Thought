from cadquery import cq

# Define the dimensions of the outer trapezoid
length = 0.75
width = 0.340821
height = 0.031444
right_margin = 0.16366
left_margin = 0.117823

# Sketch the outer trapezoid shape
outer_trapezoid = (cq.Sketch()
                       .rect(length, width)
                       .vertices()
                       .fillet(right_margin)
                       .fillet(left_margin))

# Extrude the outer trapezoid sketch to form the solid
outer_trapezoid_solid = cq.Workplane("XY").placeSketch(outer_trapezoid).extrude(height)

# Define the dimensions of the inner trapezoidal hole
hole_length = length - 2*0.047166
hole_width = width - 2*0.047166
hole_height = height
hole_right_margin = right_margin - 0.047166
hole_left_margin = left_margin - 0.047166

# Sketch the inner trapezoidal hole
inner_trapezoid = (cq.Sketch()
                       .rect(hole_length, hole_width)
                       .vertices()
                       .fillet(hole_right_margin)
                       .fillet(hole_left_margin))

# Extrude the inner trapezoidal hole through the outer trapezoid
inner_trapezoid_solid = cq.Workplane("XY").placeSketch(inner_trapezoid).extrude(hole_height)

# Perform boolean operation to subtract the inner trapezoid from the outer trapezoid
result = outer_trapezoid_solid.cut(inner_trapezoid_solid)

# Export the result as an STL file
result.val().exportStl("Const.stl")